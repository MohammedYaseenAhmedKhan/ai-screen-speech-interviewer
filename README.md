\# 🎤 AI-Driven Automated Interviewer



An AI-powered real-time technical interviewer that analyzes both speech and screen content to conduct adaptive interviews.



\##  Features



\-  Real-time Speech-to-Text using Whisper

\-  Live Screen Capture with OCR (Tesseract)

\-  Context-aware Question Generation using Gemini

\-  Multi-round Follow-up Questions

\-  Automated Technical Evaluation

\-  WebSocket-based Live UI



---



\##  Architecture



Microphone → Whisper ASR

Screen → MSS Capture → Tesseract OCR

↓

Context Engine (State Machine)

↓

Gemini LLM

↓

FastAPI WebSocket

↓

Live Frontend UI





---



\##  How It Works



1\. Student presents project.

2\. System captures speech and screen.

3\. Extracted context is sent to Gemini.

4\. AI generates adaptive technical questions.

5\. Multi-round follow-ups occur.

6\. Final structured evaluation is produced.



---



\##  Tech Stack



\- Python

\- FastAPI

\- Whisper (faster-whisper)

\- Gemini API

\- Tesseract OCR

\- MSS Screen Capture

\- WebSockets

\- HTML + JS Frontend



---



\##  Running the Project



\### Backend



```bash

uvicorn backend.main:app --reload

Frontend

cd frontend

python -m http.server 5500

Open:



http://127.0.0.1:5500

&nbsp;Future Improvements

Browser-based screen sharing (WebRTC)



Latency optimization



Improved OCR region detection



Model quantization for lightweight deployment



Author

Mohammed Yaseen Ahmed

