import os
import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from feature_extraction import extract_basic_features

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "voice_dataset")
MODEL_DIR = os.path.join(BASE_DIR, "models")
os.makedirs(MODEL_DIR, exist_ok=True)

MODEL_PATH = os.path.join(MODEL_DIR, "alzheimers_model.pkl")
SCALER_PATH = os.path.join(MODEL_DIR, "scaler.pkl")

def build_dataset():
    features = []
    labels = []

    # Healthy voices → label 0
    healthy_dir = os.path.join(DATA_DIR, "Healthy")
    for file in os.listdir(healthy_dir):
        if file.endswith(".wav"):
            path = os.path.join(healthy_dir, file)
            df = extract_basic_features(path)
            if df is not None:
                features.append(df.iloc[0].values)
                labels.append(0)

    # Non-Healthy voices → label 1
    not_healthy_dir = os.path.join(DATA_DIR, "Not_Healthy")
    for file in os.listdir(not_healthy_dir):
        if file.endswith(".wav"):
            path = os.path.join(not_healthy_dir, file)
            df = extract_basic_features(path)
            if df is not None:
                features.append(df.iloc[0].values)
                labels.append(1)

    # Create dataframe
    X = pd.DataFrame(features, columns=df.columns)
    y = np.array(labels)
    return X, y

def train():
    print(" Extracting features...")
    X, y = build_dataset()

    print(f" Dataset built: {X.shape[0]} samples, {X.shape[1]} features")

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # Scale
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # Train model
    print(" Training model...")
    model = RandomForestClassifier(random_state=42)
    model.fit(X_train, y_train)

    # Evaluate
    y_pred = model.predict(X_test)
    print("\n Accuracy:", accuracy_score(y_test, y_pred))
    print("\n Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
    print("\n Classification Report:\n", classification_report(y_test, y_pred))

    # Save
    joblib.dump(model, MODEL_PATH)
    joblib.dump(scaler, SCALER_PATH)
    print(f"\n Model saved at: {MODEL_PATH}")
    print(f" Scaler saved at: {SCALER_PATH}")

if __name__ == "__main__":
    train()
