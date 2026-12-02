
from agents import get_llm
from prompts import (
    SKILL_ANALYSIS_PROMPT,
    BUSINESS_IDEA_PROMPT,
    BUSINESS_PLAN_PROMPT
)


def skill_analysis_tool(skills, interests, experience, goal):
    llm = get_llm()

    prompt = f"""
    {SKILL_ANALYSIS_PROMPT}

    User Skills: {skills}
    Interests: {interests}
    Experience: {experience}
    Business Goal: {goal}
    """

    response = llm.invoke(prompt)
    return response.content


def business_idea_tool(skills, interests, experience, goal):
    llm = get_llm()

    prompt = f"""
    {BUSINESS_IDEA_PROMPT}

    User Skills: {skills}
    Interests: {interests}
    Experience: {experience}
    Business Goal: {goal}
    """

    response = llm.invoke(prompt)
    return response.content


def business_plan_tool(business_idea, skills, goal):
    llm = get_llm()

    prompt = f"""
    {BUSINESS_PLAN_PROMPT}

    Business Idea: {business_idea}
    Existing Skills: {skills}
    Business Goal: {goal}
    """

    response = llm.invoke(prompt)
    return response.content
