# AI Gym Coach

[![Live Demo](https://img.shields.io/badge/Live_Demo-Open_the_app-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://dhruv-ai-gym-coach.streamlit.app/)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![MediaPipe](https://img.shields.io/badge/MediaPipe-0097A7?style=flat-square&logo=google&logoColor=white) ![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white) ![WebRTC](https://img.shields.io/badge/WebRTC-333333?style=flat-square&logo=webrtc&logoColor=white) ![Groq LLM](https://img.shields.io/badge/Groq_LLM-F54703?style=flat-square)

A real-time AI personal trainer that runs in your browser. It watches you exercise
through your webcam, counts your reps, checks your form, and gives spoken coaching
cues powered by an AI model.

## Features

- **Pose detection** with Google MediaPipe (33 body landmarks, in real time)
- **Rep counting and form checks** for 5 exercises: squats, push-ups, biceps curls,
  shoulder press, and lunges
- **Live metrics**: joint angles, depth, body alignment, balance, swing detection
- **AI voice coach**: short spoken cues for form problems, finished sets, and
  workout start/end (Groq LLM + Google Text-to-Speech)
- **Workout plans and history**: choose sets and reps; completed sets are saved per user
- **Landing page** (`LandingPage/`): a static showcase page for the project

## Tech stack

Python · Streamlit · streamlit-webrtc · MediaPipe · OpenCV · Groq API · gTTS · SQLite · pandas

## Quick start (Windows)

1. Double-click **`install.bat`**. It installs Python 3.11 if needed (MediaPipe
   doesn't support newer Python versions), installs all packages, and creates a
   `.env` file. Paste your free Groq API key (https://console.groq.com) after
   `GROQ_API_KEY=` and save.
2. Double-click **`run.bat`**. The app opens at http://localhost:8502. Allow
   camera access when the browser asks.

## Manual setup

```bash
python3.11 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r app/requirements.txt
cp .env.example .env               # then add your GROQ_API_KEY
cd app
streamlit run main.py
```

## Project structure

```
app/
  main.py                 Streamlit app (sidebar plan, live video, history)
  core/                   Base exercise class (angle maths)
  detectors/              One rep/form detector per exercise
  ml_models/              MediaPipe pose landmarker model
  services/
    coaching/             Groq LLM coach, text-to-speech, voice pipeline
    vision/               Webcam frame processor (pose + overlays)
    tracking/             Syncs live metrics, saves completed sets
    persistence/          SQLite storage for users and workouts
  requirements.txt        Python packages
LandingPage/              Static landing page (HTML/CSS)
packages.txt              Linux packages for Streamlit Community Cloud (must be at the repo root)
```

## Deploying (Streamlit Community Cloud)

Main file path: `app/main.py`. Choose Python 3.11 in Advanced settings and add
these Secrets:

```toml
GROQ_API_KEY = "gsk_..."
HF_TOKEN = "hf_..."   # free Hugging Face read token - lets the webcam stream connect through a TURN relay
```

Without `HF_TOKEN` the live video may fail to connect on many networks once deployed.

## Notes

- The voice coach is optional: without a Groq key, pose tracking and rep counting
  still work.
- Sign-in is by username only and history is stored in a local SQLite file, so
  this is a demo setup rather than a secure multi-user service.
