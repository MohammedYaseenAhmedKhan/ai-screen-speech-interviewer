def build_question_prompt(screen_text: str, transcript: str) -> str:
    return f"""
You are an AI technical interviewer.

Screen Content:
{screen_text}

Transcript:
{transcript}

Ask one deep technical question that evaluates implementation understanding.
"""


def build_followup_prompt(question: str, answer: str) -> str:
    return f"""
Previous Question:
{question}

Student Answer:
{answer}

Ask a deeper follow-up question to assess technical depth.
"""


def build_evaluation_prompt(screen_text: str, transcript: str, history: list) -> str:
    return f"""
Screen Content:
{screen_text}

Transcript:
{transcript}

Conversation History:
{history}

Evaluate student on:
- Technical Depth (1-10)
- Clarity (1-10)
- Originality (1-10)
- Understanding of Implementation (1-10)

Return JSON like:
{{
  "Technical Depth": number,
  "Clarity": number,
  "Originality": number,
  "Understanding": number,
  "Feedback": "detailed feedback"
}}
"""
