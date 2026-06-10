import streamlit as st
from pypdf import PdfReader
import google.generativeai as genai
import re
from dotenv import load_dotenv
import os

# Load Gemini API key from .env
load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")
if not gemini_api_key:
    st.error("Missing GEMINI_API_KEY in .env. Add GEMINI_API_KEY=your_key and restart.")
else:
    genai.configure(api_key=gemini_api_key)

model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Interview Assistant")

# Score Storage
if "scores" not in st.session_state:
    st.session_state["scores"] = []

if "questions" not in st.session_state:
    st.session_state["questions"] = ""

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded_file:

    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:
        extracted = page.extract_text()

        if extracted:
            text += extracted

    st.success("Resume Uploaded Successfully!")

    # Structured Resume Summary
    st.subheader("📄 Resume Summary")

    summary_prompt = f"""
    Extract and organize this resume.

    Return ONLY in this format:

    👤 Personal Details
    - Name:
    - Phone:
    - Email:

    🎓 Education
    - Degree:
    - College:
    - CGPA:

    💻 Technical Skills
    - Programming:
    - Web Technologies:
    - Database:
    - Tools:

    🚀 Projects
    - Project 1:
    - Project 2:

    📜 Certifications
    - ...

    🏆 Achievements
    - ...

    Resume:
    {text}
    """

    summary_response = model.generate_content(summary_prompt)

    st.write(summary_response.text)

    st.divider()

    # Generate Questions
    if st.button("Generate Questions"):

        prompt = f"""
        Act as a senior software engineering interviewer.

        Based on this resume:

        {text}

        Generate:

        3 HR Questions

        4 Technical Questions

        3 Project-Based Questions

        Number them clearly.
        """

        try:
            response = model.generate_content(prompt)
            st.write(response.text)
            st.session_state["questions"] = response.text
        except Exception as e:
            st.error("Gemini API limit reached. Please try again later.")
            st.error(str(e))

# Show Questions
if st.session_state["questions"]:

    st.subheader("🎯 Interview Questions")

    st.write(st.session_state["questions"])

st.divider()

# Evaluation Section
st.subheader("📝 Answer Evaluation")

question = st.text_area(
    "Interview Question"
)

answer = st.text_area(
    "Your Answer"
)

if st.button("Evaluate Answer"):

    if question and answer:

        prompt = f"""
        You are a software engineering interviewer.

        Interview Question:
        {question}

        Candidate Answer:
        {answer}

        Evaluate the answer and return only:

        Score: X/10

        Strengths:
        - Point 1
        - Point 2

        Weaknesses:
        - Point 1
        - Point 2

        Feedback:
        (2-3 lines)

        Ideal Answer:
        (Short interview-ready answer)
        """

        response = model.generate_content(prompt)

        st.subheader("📊 Evaluation Result")

        st.write(response.text)

        # Extract Score
        match = re.search(r"Score:\s*(\d+)", response.text)

        if match:
            score = int(match.group(1))
            st.session_state["scores"].append(score)

# Score Dashboard
if st.session_state["scores"]:

    st.divider()

    st.subheader("📈 Performance Dashboard")

    avg_score = (
        sum(st.session_state["scores"])
        / len(st.session_state["scores"])
    )

    best_score = max(st.session_state["scores"])

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Attempts",
        len(st.session_state["scores"])
    )

    col2.metric(
        "Average Score",
        round(avg_score, 2)
    )

    col3.metric(
        "Best Score",
        best_score
    )