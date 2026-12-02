
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm():
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing. Check your .env file."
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
