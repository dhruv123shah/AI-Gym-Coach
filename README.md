# 🏋️ AI Gym Coach

### A personal trainer that watches your form through your webcam

[![Live Demo](https://img.shields.io/badge/Live_Demo-Open_the_app-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://dhruv-ai-gym-coach.streamlit.app/)

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white) ![MediaPipe](https://img.shields.io/badge/MediaPipe-0097A7?style=flat-square&logo=google&logoColor=white) ![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white) ![WebRTC](https://img.shields.io/badge/WebRTC-333333?style=flat-square&logo=webrtc&logoColor=white) ![Groq LLM](https://img.shields.io/badge/Groq_LLM-F54703?style=flat-square) [![CI](https://github.com/dhruv123shah/AI-Gym-Coach/actions/workflows/ci.yml/badge.svg)](https://github.com/dhruv123shah/AI-Gym-Coach/actions/workflows/ci.yml)

## Why I built it

When you work out alone, nobody tells you that your back is rounding or that you're only going halfway down. Bad form means slower progress and a higher chance of injury. Personal trainers are expensive, but almost everyone has a webcam.

**AI Gym Coach** turns that webcam into a coach. Pick an exercise, start moving, and the app counts your reps, checks your form on every frame, and talks to you while you train.

## What it does

- 👀 **Tracks your body in real time.** Google MediaPipe finds 33 points on your body (shoulders, elbows, hips, knees and so on) in every video frame.
- 🔢 **Counts reps for 5 exercises:** squats, push-ups, biceps curls, shoulder press and lunges.
- ✅ **Checks your form**: joint angles, how deep you go, body alignment, balance, and whether you're swinging the weight.
- 🗣️ **Talks to you.** Short spoken tips when your form slips, when you finish a set, and at the start and end of a workout. The tips are written by an AI model (Groq) and read out loud with Google Text-to-Speech.
- 📋 **Plans and history.** Choose your sets and reps, and every finished set is saved so you can look back at past workouts.

## How it works

1. Your browser sends the webcam video to the app (using WebRTC).
2. For each frame, **MediaPipe** finds your body's key points and **OpenCV** draws them on the video.
3. Each exercise has its own **detector** that measures joint angles to decide when a rep starts and ends, and whether your form is good.
4. When something needs a comment, the **AI coach** writes a short tip and turns it into speech.
5. Finished sets are saved in a small **SQLite** database.

## Try it

**Online:** open the [live demo](https://dhruv-ai-gym-coach.streamlit.app/), allow camera access, pick an exercise and start. If the app is asleep, click the wake-up button and wait about 30 seconds.

**On Windows (easiest):**

1. Double-click **`install.bat`**. It installs Python 3.11 if needed (MediaPipe doesn't support newer versions yet), installs everything, and creates a `.env` file. Paste your free Groq API key from [console.groq.com](https://console.groq.com) after `GROQ_API_KEY=` and save.
2. Double-click **`run.bat`**. The app opens at http://localhost:8502. Allow camera access when the browser asks.

**Any system (manual):**

```bash
python3.11 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r app/requirements.txt
cp .env.example .env               # then add your GROQ_API_KEY
cd app
streamlit run main.py
```

The voice coach is optional. Without a Groq key, body tracking and rep counting still work.

## Tests

The rep counters and angle maths are tested with fake body landmarks, so no camera is needed:

```bash
pip install -r requirements-dev.txt
pytest
```

## Tech stack

| Part | Tools |
|---|---|
| App and video | Streamlit, streamlit-webrtc |
| Body tracking | MediaPipe Pose Landmarker, OpenCV |
| AI coach | Groq API, gTTS (Google Text-to-Speech) |
| Storage | SQLite, pandas |

<details>
<summary><b>Project structure</b></summary>

```
app/
  main.py                 Streamlit app (sidebar plan, live video, history)
  core/                   Base exercise class (angle maths)
  detectors/              One rep and form detector per exercise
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

</details>

<details>
<summary><b>Deploy your own copy for free (Streamlit Community Cloud)</b></summary>

Main file path: `app/main.py`. Choose Python 3.11 in Advanced settings and add these Secrets:

```toml
GROQ_API_KEY = "gsk_..."
HF_TOKEN = "hf_..."   # free Hugging Face read token: lets the webcam stream connect through a TURN relay
```

Without `HF_TOKEN`, the live video may fail to connect on many networks once deployed.

</details>

## Good to know

- Sign-in is by username only and history is stored in a local SQLite file, so this is a demo setup, not a secure multi-user service.
- Stand so your whole body is in the frame, with decent lighting, for the best tracking.

## What I'd add next

- More exercises (deadlifts, planks, jumping jacks)
- Smoother performance on phones
- Progress charts across weeks
- Proper user accounts with a cloud database
