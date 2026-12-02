
import os
import streamlit as st

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm():

    # First check local .env file
    api_key = os.getenv("GROQ_API_KEY")

    # If unavailable, check Streamlit Cloud secrets
    if not api_key:
        try:
            api_key = st.secrets["GROQ_API_KEY"]
        except Exception:
            api_key = None

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing. Configure it in .env "
            "or Streamlit Cloud Secrets."
        )

    return ChatGroq(
        model="openai/gpt-oss-120b",
        groq_api_key=api_key,
        temperature=0.3,
        max_retries=3
    )


def analyze_skills(skills, interests, experience, goal):

    llm = get_llm()

    prompt = f"""
    You are an expert AI business advisor.

    Skills: {skills}
    Interests: {interests}
    Experience: {experience}
    Business Goal: {goal}

    Provide:
    1. Existing strengths
    2. Missing skills
    3. Recommended skills to learn
    4. Three suitable business ideas
    5. A practical business roadmap

    Give realistic and beginner-friendly suggestions.
    """

    response = llm.invoke(prompt)

    return response.content
