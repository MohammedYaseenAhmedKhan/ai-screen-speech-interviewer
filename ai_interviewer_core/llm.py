import sys
import os

# Add parent directory (hackathon_project) to path
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

from services.gemini_service import generate_response


def generate_question(transcript, screen_text):
    prompt = f"""
    You are an AI technical interviewer.

    Student explanation:
    {transcript}

    Screen content:
    {screen_text}

    Ask ONE deep, specific technical question.
    """

    return generate_response(prompt)


def evaluate_student(transcript):
    prompt = f"""
    Evaluate the student's explanation below.

    {transcript}

    Return structured evaluation:
    - Technical depth (1-10)
    - Clarity (1-10)
    - Implementation understanding (1-10)
    - Strengths
    - Improvements
    """

    return generate_response(prompt)
