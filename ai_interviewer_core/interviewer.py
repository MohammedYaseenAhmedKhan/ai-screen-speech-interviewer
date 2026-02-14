from asr import record_and_transcribe
from ocr import capture_screen_text
from llm import generate_question, evaluate_student

transcript_buffer = ""


def append_without_repetition(buffer, new_text):
    if not new_text:
        return buffer

    new_words = new_text.split()
    buffer_words = buffer.split()

    overlap_size = 6

    if len(buffer_words) >= overlap_size and len(new_words) >= overlap_size:
        if buffer_words[-overlap_size:] == new_words[:overlap_size]:
            return buffer

    return buffer + " " + new_text


def run_interview():
    global transcript_buffer

    print("\n🎤 AI Interview Started\n")

    round_number = 0
    max_rounds = 2  # number of questions before evaluation

    # -----------------------------
    # PHASE 1 — Student Presentation
    # -----------------------------
    while len(transcript_buffer) < 120:
        speech = record_and_transcribe(duration=6)

        if speech:
            transcript_buffer = append_without_repetition(
                transcript_buffer, speech.strip()
            )

            print("\n📝 Transcript So Far:")
            print(transcript_buffer)

    # -----------------------------
    # PHASE 2 — Question Loop
    # -----------------------------
    while round_number < max_rounds:
        print("\n📺 Capturing Screen Context...")
        screen_text = capture_screen_text()

        print("\n🤖 Generating Interview Question...\n")

        question = generate_question(transcript_buffer, screen_text)

        print("===================================")
        print(f"🎯 AI Question {round_number + 1}:")
        print(question)
        print("===================================")

        round_number += 1

        # Collect student's answer
        print("\n🎙 Please answer the question...\n")

        answer_buffer = ""

        while len(answer_buffer) < 80:
            speech = record_and_transcribe(duration=6)

            if speech:
                answer_buffer = append_without_repetition(answer_buffer, speech.strip())

                print("\n📝 Answer So Far:")
                print(answer_buffer)

        transcript_buffer += " " + answer_buffer

    # -----------------------------
    # PHASE 3 — Final Evaluation
    # -----------------------------
    print("\n📊 Generating Final Evaluation...\n")

    evaluation = evaluate_student(transcript_buffer)

    print("===================================")
    print("📈 Final Evaluation:")
    print(evaluation)
    print("===================================")

    print("\n🏁 Interview Complete.\n")
