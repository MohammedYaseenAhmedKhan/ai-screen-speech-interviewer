import asyncio
from backend.asr_engine import transcribe_chunk
from backend.websocket_manager import manager
from services.gemini_service import generate_response
from services.screen_capture_service import capture_full_screen
from services.ocr_service import extract_text_from_image


STATE = "PRESENTATION"
transcript_buffer = ""
question_round = 0
MAX_ROUNDS = 2


def append_without_overlap(buffer, new_text):
    if not new_text:
        return buffer

    new_words = new_text.split()
    buffer_words = buffer.split()
    overlap_size = 6

    if len(buffer_words) >= overlap_size and len(new_words) >= overlap_size:
        if buffer_words[-overlap_size:] == new_words[:overlap_size]:
            return buffer

    return buffer + " " + new_text


async def interview_loop():
    global transcript_buffer, STATE, question_round

    print("Interview Engine Started (Screen + Speech Enabled)")

    while True:

        speech = transcribe_chunk()

        if speech:
            transcript_buffer = append_without_overlap(transcript_buffer, speech)

            await manager.broadcast({"type": "transcript", "data": transcript_buffer})

            print("Transcript:", transcript_buffer)
            print("Length:", len(transcript_buffer), "State:", STATE)

        # ---------------- PRESENTATION PHASE ----------------
        if STATE == "PRESENTATION" and len(transcript_buffer) > 60:

            print("Capturing Screen Context...")

            try:
                image = capture_full_screen()
                screen_text = extract_text_from_image(image)
            except Exception as e:
                print("Screen Capture Error:", e)
                screen_text = ""

            print("Generating Question 1...")

            question = generate_response(
                f"""
            You are an AI technical interviewer.

            Student speech:
            {transcript_buffer}

            Screen content:
            {screen_text}

            Ask ONE deep, specific technical question
            directly related to the visible screen content
            and the explanation.
            """
            )

            await manager.broadcast({"type": "question", "data": question})

            transcript_buffer = ""
            STATE = "ANSWER"
            question_round = 1
            continue

        # ---------------- ANSWER PHASE ----------------
        if STATE == "ANSWER" and len(transcript_buffer) > 40:

            if question_round < MAX_ROUNDS:

                print("Capturing Screen for Follow-up...")

                try:
                    image = capture_full_screen()
                    screen_text = extract_text_from_image(image)
                except Exception as e:
                    print("Screen Capture Error:", e)
                    screen_text = ""

                print("Generating Follow-up Question...")

                question = generate_response(
                    f"""
                Student answer:
                {transcript_buffer}

                Current screen content:
                {screen_text}

                Ask ONE deeper follow-up question
                testing implementation understanding.
                """
                )

                await manager.broadcast({"type": "question", "data": question})

                transcript_buffer = ""
                question_round += 1
                continue

            else:
                STATE = "EVALUATION"
                continue

        # ---------------- EVALUATION PHASE ----------------
        if STATE == "EVALUATION":

            print("Generating Final Evaluation...")

            evaluation = generate_response(
                f"""
            Provide structured evaluation for the student's performance.

            - Technical Depth (1-10)
            - Clarity (1-10)
            - Implementation Understanding (1-10)
            - Strengths
            - Improvements
            """
            )

            await manager.broadcast({"type": "evaluation", "data": evaluation})

            transcript_buffer = ""
            question_round = 0
            STATE = "PRESENTATION"

        await asyncio.sleep(1)
