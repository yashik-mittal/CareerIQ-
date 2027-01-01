
from resume_processor.skill_experience_scorer import (
    calculate_skill_experience_scores
)


def calculate_candidate_skill_strength(skill_context):

    scored_skills = calculate_skill_experience_scores(
        skill_context
    )

    if not scored_skills:
        return {
            "overall_strength": 0,
            "total_skills": 0,
            "strong_skills": [],
            "developing_skills": [],
            "basic_skills": [],
            "scored_skills": []
        }

    total_score = sum(
        item["experience_score"]
        for item in scored_skills
    )

    overall_strength = round(
        total_score / len(scored_skills), 2
    )

    strong_skills = []
    developing_skills = []
    basic_skills = []

    for item in scored_skills:

        score = item["experience_score"]

        if score >= 80:
            strong_skills.append(item["skill"])

        elif score >= 50:
            developing_skills.append(item["skill"])

        else:
            basic_skills.append(item["skill"])

    return {
        "overall_strength": overall_strength,
        "total_skills": len(scored_skills),
        "strong_skills": strong_skills,
        "developing_skills": developing_skills,
        "basic_skills": basic_skills,
        "scored_skills": scored_skills
    }
