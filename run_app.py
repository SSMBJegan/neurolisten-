import subprocess
import sys
import os

def check_model_exists():
    model_path = "models/model_voice.pkl"
    if not os.path.exists(model_path):
        print("❌ Trained model not found!")
        print("Run: python scripts/train_model.py")
        return False
    return True

def main():
    print("🧠 NeuroListen - Voice Analysis App")
    print("=" * 40)
    if not check_model_exists():
        return
    print("✅ Model found!")
    print("🚀 Starting Streamlit app...")
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "streamlit_app.py"])
    except KeyboardInterrupt:
        print("\n👋 App stopped by user")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
