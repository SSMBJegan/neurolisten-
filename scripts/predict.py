# scripts/predict.py
import os
import sys
import joblib
import pandas as pd
from .feature_extraction import extract_basic_features

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "alzheimers_model.pkl")
SCALER_PATH = os.path.join(BASE_DIR, "..", "models", "scaler.pkl")

# Load model and scaler
def load_model():
    if not os.path.exists(MODEL_PATH) or not os.path.exists(SCALER_PATH):
        raise FileNotFoundError("❌ Trained model or scaler not found. Run train_model.py first.")
    
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    return model, scaler

def align_features(df_new, expected_cols):
    """Aligns extracted features to expected model features."""
    df_aligned = pd.DataFrame(columns=expected_cols)
    for col in expected_cols:
        if col in df_new.columns:
            df_aligned[col] = df_new[col]
        else:
            df_aligned[col] = 0.0
    return df_aligned

def predict_from_audio(audio_path, model=None, scaler=None):
    """Predict Alzheimer’s likelihood from a single audio file."""
    if model is None or scaler is None:
        model, scaler = load_model()

    df_feat = extract_basic_features(audio_path)
    df_feat = df_feat.fillna(0.0)

    X_scaled = scaler.transform(df_feat)
    pred = model.predict(X_scaled)
    prob = model.predict_proba(X_scaled) if hasattr(model, "predict_proba") else None

    return pred[0], (prob[0].tolist() if prob is not None else None)

def batch_predict(dataset_dir):
    """Run prediction for all .wav files in a dataset folder."""
    model, scaler = load_model()
    results = []

    for root, _, files in os.walk(dataset_dir):
        for file in files:
            if file.endswith(".wav"):
                file_path = os.path.join(root, file)
                pred, prob = predict_from_audio(file_path, model, scaler)
                label = "Healthy" if pred == 0 else "Not Healthy"
                results.append((file, label, prob))
                print(f" {file} → {label} | Probabilities: {prob}")

    return results

if __name__ == "__main__":
    if len(sys.argv) == 2:
        audio_file = sys.argv[1]
        model, scaler = load_model()
        pred, prob = predict_from_audio(audio_file, model, scaler)
        label = "Healthy" if pred == 0 else "Not Healthy"
        print(f"\n Prediction for {audio_file}: {label}")
        if prob:
            print(f"Class Probabilities: {prob}")
    else:
        dataset_dir = os.path.join(BASE_DIR, "..", "voice_dataset")
        print(f" Running batch prediction on: {dataset_dir}")
        batch_predict(dataset_dir)
