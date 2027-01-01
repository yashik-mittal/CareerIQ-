
from resume_processor.job_matcher import match_resume_with_job
from resume_processor.semantic_matcher import calculate_semantic_similarity
from resume_processor.context_aware_matcher import (
    calculate_context_aware_match
)


def calculate_advanced_hybrid_match(
    resume_text,
    resume_skills,
    job_description,
    job_skills
):

    # STEP 1: Calculate exact skill match
    skill_result = match_resume_with_job(
        resume_skills,
        job_skills
    )

    skill_score = skill_result["match_percentage"]

    # STEP 2: Calculate TF-IDF similarity
    semantic_score = calculate_semantic_similarity(
        resume_text,
        job_description
    )

    # STEP 3: Calculate context-aware match
    context_result = calculate_context_aware_match(
        resume_text,
        job_description
    )

    context_score = context_result["context_match_score"]

    # STEP 4: Calculate advanced hybrid score
    final_score = (
        skill_score * 0.50
        + semantic_score * 0.20
        + context_score * 0.30
    )

    final_score = round(final_score, 2)

    # STEP 5: Return complete result
    return {
        "skill_score": skill_score,
        "semantic_score": semantic_score,
        "context_score": context_score,
        "final_score": final_score,
        "matched_skills": skill_result["matched_skills"],
        "missing_skills": skill_result["missing_skills"],
        "skill_details": context_result["skill_details"]
    }
