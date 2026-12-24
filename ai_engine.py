
import os
import json
import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load local .env file (for VS Code)
load_dotenv()

# Read API key from Streamlit Cloud Secrets first,
# then fall back to local environment variables.
try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
except (KeyError, FileNotFoundError):
    API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Configure it in Streamlit Secrets or your local .env file."
    )

API_KEY = API_KEY.strip()

client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash-lite"


def generate_question(role, difficulty):

    prompt = f"""
    You are an expert technical interviewer.

    Generate ONE original technical interview question.

    Job role: {role}
    Difficulty: {difficulty}

    Requirements:
    - Make the question relevant to the selected role.
    - Avoid generic questions.
    - Return only the question.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text.strip()


def evaluate_answer(role, question, answer):

    prompt = f"""
    You are an experienced technical interviewer.

    Evaluate this candidate's interview answer.

    Role: {role}
    Question: {question}
    Candidate answer: {answer}

    Evaluate fairly. Do not reward length alone.
    Score based on relevance, accuracy, clarity and completeness.

    Return ONLY valid JSON in this format:
    {{
        "score": 75,
        "relevance": 80,
        "accuracy": 70,
        "clarity": 75,
        "completeness": 75,
        "strengths": ["Good explanation"],
        "weaknesses": ["Missing a practical example"],
        "suggestions": ["Include a real-world example"],
        "improved_answer": "A better version of the answer"
    }}

    All scores must be between 0 and 100.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    result = response.text.strip()

    if result.startswith("```"):
        result = result.replace("```json", "").replace("```", "").strip()

    return json.loads(result)
