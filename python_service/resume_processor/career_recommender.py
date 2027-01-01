
from resume_processor.job_config import (
    get_available_roles,
    get_job_description
)

from resume_processor.skill_extractor import extract_skills

from resume_processor.advanced_hybrid_matcher import (
    calculate_advanced_hybrid_match
)


def recommend_career(resume_text, resume_skills):

    recommendations = []

    # STEP 1: Get all available job roles
    available_roles = get_available_roles()

    # STEP 2: Compare resume against every role
    for role in available_roles:

        job_description = get_job_description(role)

        if not job_description:
            continue

        # Extract required skills
        job_skills = extract_skills(job_description)

        # Calculate advanced hybrid score
        result = calculate_advanced_hybrid_match(
            resume_text,
            resume_skills,
            job_description,
            job_skills
        )

        # Interpret match score
        score = result["final_score"]

        if score >= 80:
            category = "Strong Match"

        elif score >= 60:
            category = "Moderate Match"

        elif score >= 40:
            category = "Low Match"

        else:
            category = "Very Low Match"

        recommendations.append({
            "job_role": role,
            "final_score": score,
            "skill_score": result["skill_score"],
            "semantic_score": result["semantic_score"],
            "context_score": result["context_score"],
            "category": category,
            "matched_skills": result["matched_skills"],
            "missing_skills": result["missing_skills"],
            "skill_details": result["skill_details"]
        })

    # STEP 3: Rank roles by final score
    recommendations.sort(
        key=lambda item: item["final_score"],
        reverse=True
    )

    # STEP 4: Select the highest-scoring role
    best_match = recommendations[0] if recommendations else None

    return {
        "recommendations": recommendations,
        "best_match": best_match
    }
