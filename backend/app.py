from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
from utils import extract_mfcc

app = Flask(__name__)
CORS(app)

voice_model = joblib.load("model_voice.pkl")
sleep_model = joblib.load("model_sleep.pkl")

@app.route('/predict', methods=['POST'])
def predict():
    file = request.files['file']
    analysis_type = request.form['type']
    file_path = "temp.wav"
    file.save(file_path)

    features = extract_mfcc(file_path)

    if analysis_type == "voice":
        prediction = voice_model.predict([features])[0]
    else:
        prediction = sleep_model.predict([features])[0]

    result_map = {
        0: "Healthy",
        1: "Alzheimer’s Risk",
        2: "Parkinson’s Risk"
    }

    return jsonify({"result": result_map.get(prediction, "Unknown")})

if __name__ == '__main__':
    app.run(debug=True)
