import streamlit as st
from visualizer import (
    create_tfidf_graph,
    create_similarity_graph
)
from hallucination_injector import inject_hallucination
from question_answerer import answer_question
import pandas as pd
import plotly.express as px

st.header("VERSION 2")

st.set_page_config(
    page_title="AI Hallucination Lab",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 AI Hallucination Lab")
st.write("Visualizing AI Hallucinations Step by Step")

# -----------------------------------------
# Session State
# -----------------------------------------

if "step" not in st.session_state:
    st.session_state.step = 0

# -----------------------------------------
# Input Section
# -----------------------------------------

paragraph = st.text_area(
    "Enter Knowledge Base",
    height=200
)

question = st.text_input(
    "Ask a Question"
)

# -----------------------------------------
# Start Simulation
# -----------------------------------------

if st.session_state.step == 0:

    if st.button("Start Simulation"):

        st.session_state.original_text = paragraph

        st.session_state.question = question

        st.session_state.hallucinated_text = inject_hallucination(
            paragraph
        )

        st.session_state.original_result = answer_question(
            st.session_state.original_text,
            st.session_state.question
        )

        st.session_state.hallucinated_result = answer_question(
            st.session_state.hallucinated_text,
            st.session_state.question
        )

        st.session_state.step = 1

        st.rerun()

# -----------------------------------------
# STEP 1
# -----------------------------------------

if st.session_state.step >= 1:

    st.divider()

    st.header("✅ Step 1 : Original Knowledge Base")

    st.success(
        st.session_state.original_text
    )

    st.info(
        "This is the ground truth provided by the user."
    )

# -----------------------------------------
# STEP 2
# -----------------------------------------

if st.session_state.step >= 2:

    st.divider()

    st.header("⚠️ Step 2 : Hallucinated Knowledge Base")

    st.warning(
        st.session_state.hallucinated_text
    )

    st.info(
        "A copy of the original paragraph was created and factual entities were intentionally corrupted."
    )

# -----------------------------------------
# STEP 3
# -----------------------------------------

if st.session_state.step >= 3:

    st.divider()

    st.header("🔍 Step 3 : Retrieved Sentences")

    st.write("Original KB Answer:")

    st.success(
        st.session_state.original_result["answer"]
    )

    st.write("Hallucinated KB Answer:")

    st.error(
        st.session_state.hallucinated_result["answer"]
    )

# -----------------------------------------
# STEP 4
# -----------------------------------------

if st.session_state.step >= 4:

    st.divider()

    st.header("📊 Step 4 : TF-IDF Word Importance")

    fig = create_tfidf_graph(
        st.session_state.original_result["tfidf"]
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# -----------------------------------------
# STEP 5
# -----------------------------------------

if st.session_state.step >= 5:

    st.divider()

    st.header("📈 Step 5 : Cosine Similarity")

    fig = create_similarity_graph(

        st.session_state.original_result["sentences"],

        st.session_state.original_result["similarities"]

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# -----------------------------------------
# STEP 6
# -----------------------------------------

if st.session_state.step >= 6:

    st.divider()

    st.header("🚨 Step 6 : Hallucination Detection")

    if (
        st.session_state.original_result["answer"]
        !=
        st.session_state.hallucinated_result["answer"]
    ):

        st.error("Hallucination Detected!")

    else:

        st.success("No Hallucination Detected")

# -----------------------------------------
# STEP 7
# -----------------------------------------

if st.session_state.step >= 7:

    st.divider()

    st.header("⚖️ Final Comparison")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Hallucinated AI")

        st.error(
            st.session_state.hallucinated_result["answer"]
        )

    with col2:

        st.subheader("RAG Corrected")

        st.success(
            st.session_state.original_result["answer"]
        )

# -----------------------------------------
# Navigation
# -----------------------------------------

if st.session_state.step >= 1:

    st.divider()

    if st.button("Next Step →"):
        st.session_state.step += 1
        st.rerun()

st.write("Current Step =", st.session_state.step)