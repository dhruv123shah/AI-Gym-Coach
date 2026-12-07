"""Checks that every package and model the gym coach needs can be loaded."""
import importlib
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ok = True

print(f"Python {sys.version.split()[0]}")
for name in ["streamlit", "streamlit_webrtc", "mediapipe", "cv2", "pandas", "numpy",
             "groq", "gtts", "dotenv", "av"]:
    try:
        importlib.import_module(name)
        print(f"[OK]   {name}")
    except Exception as exc:
        ok = False
        print(f"[FAIL] {name}: {exc}")

try:
    from mediapipe.tasks import python as mp_python
    from mediapipe.tasks.python import vision
    model = ROOT / "Main App" / "ml_models" / "pose_landmarker_full.task"
    opts = vision.PoseLandmarkerOptions(base_options=mp_python.BaseOptions(model_asset_path=str(model)))
    vision.PoseLandmarker.create_from_options(opts).close()
    print("[OK]   pose detection model loads")
except Exception as exc:
    ok = False
    print(f"[FAIL] pose detection model: {exc}")

try:
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")
    print("[OK]   GROQ_API_KEY found" if os.getenv("GROQ_API_KEY")
          else "[WARN] GROQ_API_KEY is empty in .env - voice coaching will be off")
except Exception:
    pass

print("\nRESULT:", "ALL REQUIRED PACKAGES OK" if ok else "SOME CHECKS FAILED")
