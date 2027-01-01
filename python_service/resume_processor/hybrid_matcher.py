
from resume_processor.job_matcher import match_resume_with_job

from resume_processor.semantic_matcher import calculate_semantic_similarity


def calculate_hybrid_match(
    resume_text,
    resume_skills,
    job_description,
    job_skills
):

    # STEP 1: Calculate skill-based matching
    skill_result = match_resume_with_job(
        resume_skills,
        job_skills
    )

    skill_score = skill_result["match_percentage"]

    # STEP 2: Calculate semantic matching
    semantic_score = calculate_semantic_similarity(
        resume_text,
        job_description
    )

    # STEP 3: Calculate weighted final score
    final_score = (
        (skill_score * 0.70) +
        (semantic_score * 0.30)
    )

    final_score = round(final_score, 2)

    # STEP 4: Interpret final score
    if final_score >= 80:

        category = "Strong Match"

    elif final_score >= 60:

        category = "Moderate Match"

    elif final_score >= 40:

        category = "Low Match"

    else:

        category = "Very Low Match"

    # STEP 5: Return complete result
    return {

        "skill_score": skill_score,

        "semantic_score": semantic_score,

        "final_score": final_score,

        "category": category,

        "matched_skills": skill_result["matched_skills"],

        "missing_skills": skill_result["missing_skills"]

    }
