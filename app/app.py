import sys
import os
import json
import time
import streamlit as st
from streamlit_autorefresh import st_autorefresh

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
sys.path.append(project_root)

from services.screen_capture_service import capture_screen
from services.ocr_service import extract_text_from_image
from services.gemini_service import generate_response
from services.stt_service import record_audio, transcribe_audio
from utils.prompts import *
from utils.session_manager import initialize_session

st.set_page_config(page_title="AI Interviewer", layout="wide")
st.title("🎤 AI Real-Time Project Interviewer")

initialize_session()

if "running" not in st.session_state:
    st.session_state.running = False

if "question_generated" not in st.session_state:
    st.session_state.question_generated = False

# -----------------------------
# START / STOP
# -----------------------------

col1, col2 = st.columns(2)

with col1:
    if st.button("▶ Start Interview"):
        st.session_state.running = True

with col2:
    if st.button("⏹ Stop Interview"):
        st.session_state.running = False

# -----------------------------
# AUTO LOOP (every 3 sec)
# -----------------------------

if st.session_state.running:
    st_autorefresh(interval=3000, key="auto_loop")

    # 1️⃣ Capture screen
    image = capture_screen()
    screen_text = extract_text_from_image(image)
    st.session_state.screen_text = screen_text

    # 2️⃣ Record 3 sec audio
    audio, sr = record_audio(duration=3)
    transcript_chunk = transcribe_audio(audio, sr)
    st.session_state.transcript_text += " " + transcript_chunk

# -----------------------------
# DISPLAY LIVE CONTEXT
# -----------------------------

st.subheader("📺 Live Screen Context")
st.text_area("Screen Content", st.session_state.screen_text, height=150)

st.subheader("🎙 Live Transcript")
st.text_area("Transcript", st.session_state.transcript_text, height=200)

# -----------------------------
# AUTO QUESTION GENERATION
# -----------------------------

if (
    st.session_state.running
    and not st.session_state.question_generated
    and len(st.session_state.transcript_text) > 200
):

    question = generate_response(
        build_question_prompt(
            st.session_state.screen_text, st.session_state.transcript_text
        )
    )

    st.session_state.current_question = question
    st.session_state.question_generated = True

# -----------------------------
# SHOW QUESTION
# -----------------------------

if "current_question" in st.session_state:
    st.subheader("🤖 AI Question")
    st.write(st.session_state.current_question)

# -----------------------------
# FINAL EVALUATION
# -----------------------------

if st.button("📊 Generate Evaluation"):

    evaluation = generate_response(
        build_evaluation_prompt(
            st.session_state.screen_text, st.session_state.transcript_text, []
        )
    )

    try:
        data = json.loads(evaluation)

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Technical Depth", data["technical_depth"])
        col2.metric("Clarity", data["clarity"])
        col3.metric("Originality", data["originality"])
        col4.metric("Implementation", data["implementation_understanding"])

        st.subheader("Strengths")
        st.write(data["strengths"])

        st.subheader("Improvements")
        st.write(data["improvements"])

    except:
        st.write(evaluation)
