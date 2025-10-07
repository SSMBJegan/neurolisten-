import os
import importlib.util

def check_project_structure():
    required_files = [
        "models/model_voice.pkl",
        "scripts/feature_extraction.py",
        "scripts/predict.py",
        "scripts/train_model.py",
        "voice_dataset/Voice_data.xlsx"
    ]
    print("📁 Checking project structure...")
    missing_files = []
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path}")
            missing_files.append(file_path)
    return len(missing_files) == 0

def check_dependencies():
    required_packages = [
        'streamlit', 'pandas', 'numpy', 'scikit-learn',
        'joblib', 'librosa', 'parselmouth', 'plotly', 'soundfile'
    ]
    print("\n📦 Checking dependencies...")
    missing_packages = []
    for package in required_packages:
        try:
            importlib.import_module(package if package != 'scikit-learn' else 'sklearn')
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package}")
            missing_packages.append(package)
    return len(missing_packages) == 0

def main():
    print("🧠 NeuroListen Setup Check")
    print("=" * 30)
    structure_ok = check_project_structure()
    deps_ok = check_dependencies()
    print("\n" + "=" * 30)
    if structure_ok and deps_ok:
        print("🎉 Setup complete! Run: python run_app.py")
    else:
        print("❌ Setup incomplete. Fix the issues above.")

if __name__ == "__main__":
    main()
