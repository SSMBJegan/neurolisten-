# streamlit_app.py
import streamlit as st
import os
import tempfile
import plotly.graph_objects as go
import librosa
import soundfile as sf
from scripts.feature_extraction import extract_basic_features
from scripts.predict import load_model, predict_from_audio

# ----------------------------
# Page Config
# ----------------------------
st.set_page_config(
    page_title="NeuroListen - Voice Analysis",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ----------------------------
# Custom CSS
# ----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');
* { font-family: 'Poppins', sans-serif; }

/* Navbar */
.navbar { background: linear-gradient(90deg, #ff7e5f, #feb47b); padding: 1rem 2rem; display: flex; justify-content: space-between; align-items: center; position: sticky; top: 0; z-index: 100; border-radius: 10px; box-shadow: 0px 4px 8px rgba(0,0,0,0.2); }
.navbar a { color: white; text-decoration: none; margin: 0 1rem; font-weight: 600; transition: transform 0.3s; }
.navbar a:hover { transform: scale(1.2); }

/* Hero */
.hero { background: linear-gradient(120deg, #fbc2eb, #a6c1ee); padding: 3rem 2rem; border-radius: 15px; text-align: center; animation: fadeIn 2s ease-in-out; }
.hero h1 { font-size: 50px; font-weight: 700; color: #333; }
.hero p { font-size: 20px; max-width: 700px; margin: auto; color: #333; }

/* Cards */
.card { padding: 1.5rem; border-radius: 15px; box-shadow: 0px 8px 20px rgba(0,0,0,0.15); margin-bottom: 1.5rem; transition: transform 0.3s, box-shadow 0.3s; color: #fff; font-weight: 600; background: linear-gradient(135deg, #6a11cb, #2575fc); }
.card:hover { transform: translateY(-5px); box-shadow: 0px 12px 25px rgba(0,0,0,0.25); }

/* Service Cards */
.service-card { display: flex; align-items: center; padding: 1.5rem; border-radius: 15px; background: linear-gradient(135deg, #ff7e5f, #feb47b); box-shadow: 0px 8px 20px rgba(0,0,0,0.15); margin-bottom: 1.5rem; color: #fff; font-weight: 600; }

/* Footer */
.footer { background: linear-gradient(90deg, #f6d365, #fda085); color: white; padding: 2rem; text-align: center; border-radius: 10px; margin-top: 3rem; }
.footer a { color: #fff; font-weight: 600; text-decoration: none; }

/* Animations */
@keyframes fadeIn { 0% {opacity:0;} 100% {opacity:1;} }
</style>
""", unsafe_allow_html=True)

# ----------------------------
# Navbar
# ----------------------------
st.markdown("""
<div class="navbar">
    <div style="font-size: 28px; font-weight: 700;">🧠 NeuroListen</div>
    <div>
        <a href="#home">Home</a>
        <a href="#services">Services</a>
        <a href="#howitworks">How It Works</a>
        <a href="#about">About</a>
    </div>
</div>
""", unsafe_allow_html=True)

# ----------------------------
# Helper Functions
# ----------------------------
@st.cache_resource
def load_trained_model():
    try:
        model, scaler = load_model()  # load from scripts/predict.py
        return {"model": model, "scaler": scaler}
    except FileNotFoundError as e:
        st.error(f"❌ {str(e)}")
        st.stop()

def convert_to_wav(input_path, output_path):
    y, sr = librosa.load(input_path, sr=16000, mono=True)
    sf.write(output_path, y, sr)

def predict_audio_file(audio_file, model_bundle):
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as tmp_file:
            tmp_file.write(audio_file.read())
            temp_path = tmp_file.name

        wav_path = temp_path.replace(".wav", "_conv.wav")
        convert_to_wav(temp_path, wav_path)

        df_features = extract_basic_features(wav_path)
        X_scaled = model_bundle["scaler"].transform(df_features.fillna(0.0))

        prediction = model_bundle["model"].predict(X_scaled)[0]
        probabilities = model_bundle["model"].predict_proba(X_scaled)[0] if hasattr(model_bundle["model"], "predict_proba") else None

        os.unlink(temp_path)
        os.unlink(wav_path)
        return prediction, probabilities, df_features
    except Exception as e:
        st.error(f"❌ Error processing audio: {str(e)}")
        return None, None, None

def create_probability_chart(probabilities):
    classes = ["No Detection", "Alzheimer's & Parkinson's Detected"]
    colors = ['#00b894', '#e84393']
    fig = go.Figure(data=[go.Bar(
        x=classes, y=probabilities, marker_color=colors,
        text=[f'{prob:.1%}' for prob in probabilities],
        textposition='auto', textfont=dict(size=16, color='white')
    )])
    fig.update_layout(title="🎯 Prediction Confidence Scores", yaxis=dict(range=[0,1]))
    return fig

# ----------------------------
# Main App
# ----------------------------
def main():
    # Home / Hero Section
    st.markdown("<a name='home'></a>", unsafe_allow_html=True)
    st.markdown("""
    <div class="hero">
        <h1>NeuroListen</h1>
        <p>Detect early signs of Alzheimer's and Parkinson's through advanced voice analysis. Upload your audio and get a detailed report instantly.</p>
    </div>
    """, unsafe_allow_html=True)

    # Load model
    model_bundle = load_trained_model()

    # File uploader & prediction
    uploaded_file = st.file_uploader("Upload a voice recording", type=['wav','mp3','flac','m4a'])
    if uploaded_file is not None:
        st.audio(uploaded_file, format='audio/wav')
        if st.button("Start Analysis"):
            prediction, probabilities, features_df = predict_audio_file(uploaded_file, model_bundle)
            if prediction is not None:
                st.markdown('<div class="card"><h3>📋 Analysis Result</h3></div>', unsafe_allow_html=True)
                st.write(f"Prediction: **{prediction}**")
                if probabilities is not None:
                    fig = create_probability_chart(probabilities)
                    st.plotly_chart(fig, use_container_width=True)
                st.write("🔍 Extracted Features:")
                st.dataframe(features_df)

    # ----------------------------
    # Services Section
    st.markdown("<a name='services'></a>", unsafe_allow_html=True)
    st.markdown("""
    <div class="service-card">
        <div style="flex:1;">
            <h4>Early Detection</h4>
            <p>Identify potential cognitive decline in its early stages using advanced voice analysis.</p>
        </div>
    </div>
    <div class="service-card">
        <div style="flex:1;">
            <h4>Feature Analysis</h4>
            <p>Extract detailed audio features like MFCC, pitch, jitter, and shimmer for precise results.</p>
        </div>
    </div>
    <div class="service-card">
        <div style="flex:1;">
            <h4>Probability Visualization</h4>
            <p>See clear confidence scores and visual charts to interpret predictions easily.</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ----------------------------
    # How It Works Section
    st.markdown("<a name='howitworks'></a>", unsafe_allow_html=True)
    st.subheader("⚙️ How It Works")
    st.markdown("""
    <div class="card"><h4>Step 1: Upload Audio</h4><p>Record and upload a short voice sample in WAV, MP3, or FLAC format.</p></div>
    <div class="card"><h4>Step 2: Feature Extraction</h4><p>The app extracts voice features like MFCC, pitch, jitter, and shimmer for analysis.</p></div>
    <div class="card"><h4>Step 3: Prediction</h4><p>Our AI model analyzes your voice and predicts the likelihood of cognitive issues.</p></div>
    <div class="card"><h4>Step 4: Visual Results</h4><p>Get a clear report with probability scores and extracted feature table.</p></div>
    """, unsafe_allow_html=True)

    # ----------------------------
    # About Section
    st.markdown("<a name='about'></a>", unsafe_allow_html=True)
    st.subheader("ℹ️ About NeuroListen")
    st.markdown("""
    NeuroListen is an AI-powered voice analysis platform designed for early detection of neurological disorders like Alzheimer's and Parkinson's.
    Our mission is to provide accessible, easy-to-understand, and accurate health insights using only your voice.
    """)

    st.subheader("🌟 Benefits for Users")
    st.markdown("""
    <div class="card"><h4>Quick & Easy</h4><p>Get analysis results in minutes without any complicated procedures.</p></div>
    <div class="card"><h4>Non-invasive</h4><p>No blood tests or scans required — just a short voice sample.</p></div>
    <div class="card"><h4>Accessible Anywhere</h4><p>Use NeuroListen from home, clinic, or anywhere with internet access.</p></div>
    """, unsafe_allow_html=True)

    # ----------------------------
    # Footer
    st.markdown("""
    <div class="footer">
        © 2025 NeuroListen | 
        <a href="mailto:contact@neurolisten.com">contact@neurolisten.com</a> | 
        Follow us: <a href="#">Twitter</a> | <a href="#">LinkedIn</a>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
