import streamlit as st


def initialize_session():
    if "screen_text" not in st.session_state:
        st.session_state.screen_text = ""

    if "transcript_text" not in st.session_state:
        st.session_state.transcript_text = ""

    if "conversation_history" not in st.session_state:
        st.session_state.conversation_history = []

    if "current_question" not in st.session_state:
        st.session_state.current_question = ""
