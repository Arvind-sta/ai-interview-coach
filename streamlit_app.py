import sys
import os

# --------------------------------------------------
# Make Django app importable
# --------------------------------------------------
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "ai_interview_bot"))
sys.path.append(BASE_DIR)

import streamlit as st
from chatbot.ai_engine import generate_question, evaluate_answer

# --------------------------------------------------
# Page config
# --------------------------------------------------
st.set_page_config(page_title="AI Interview Coach", page_icon="🤖")

st.title("🤖 AI Interview Coach")
st.write("Practice AI/ML interview questions with instant feedback")

# --------------------------------------------------
# Sidebar
# --------------------------------------------------
st.sidebar.header("Interview Settings")

topic = st.sidebar.selectbox(
    "Select Topic",
    ["Machine Learning", "Deep Learning", "NLP", "LLMs", "Python"]
)

difficulty = st.sidebar.selectbox(
    "Select Difficulty",
    ["easy", "medium", "hard"]
)

# --------------------------------------------------
# Session State (CRITICAL)
# --------------------------------------------------
if "question" not in st.session_state:
    st.session_state.question = None

if "evaluation" not in st.session_state:
    st.session_state.evaluation = None

if "answered" not in st.session_state:
    st.session_state.answered = False

if "q_index" not in st.session_state:
    st.session_state.q_index = 0  # 🔥 THIS FIXES EVERYTHING

# --------------------------------------------------
# Generate First Question
# --------------------------------------------------
if st.button("🎯 Generate Question"):
    st.session_state.q_index += 1
    st.session_state.question = generate_question(topic, difficulty)
    st.session_state.answered = False
    st.session_state.evaluation = None

# --------------------------------------------------
# Show Question
# --------------------------------------------------
if st.session_state.question:
    st.subheader(f"📌 Interview Question #{st.session_state.q_index}")
    st.write(st.session_state.question)

    # 🔥 Dynamic key based on question index
    answer = st.text_area(
        "✍️ Your Answer",
        height=150,
        key=f"answer_{st.session_state.q_index}"
    )

    # --------------------------------------------------
    # Submit Answer
    # --------------------------------------------------
    if st.button("🧠 Submit Answer"):
        if answer.strip() == "":
            st.warning("⚠️ Please write an answer before submitting.")
        else:
            with st.spinner("Evaluating your answer..."):
                st.session_state.evaluation = evaluate_answer(
                    st.session_state.question,
                    answer
                )
                st.session_state.answered = True

# --------------------------------------------------
# Show Evaluation
# --------------------------------------------------
if st.session_state.answered and st.session_state.evaluation:
    st.subheader("📊 Evaluation")
    st.write(st.session_state.evaluation)

# --------------------------------------------------
# ✅ NEXT QUESTION (THIS NOW WORKS)
# --------------------------------------------------
if st.session_state.answered:
    if st.button("➡️ Next Question"):
        st.session_state.q_index += 1
        st.session_state.question = generate_question(topic, difficulty,
        previous_question=st.session_state.question)
        st.session_state.answered = False
        st.session_state.evaluation = None

