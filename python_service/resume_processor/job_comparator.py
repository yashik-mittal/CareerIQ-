
from resume_processor.job_config import (
    get_available_roles,
    get_job_description
)

from resume_processor.skill_extractor import extract_skills

from resume_processor.job_matcher import match_resume_with_job


def compare_all_job_roles(resume_skills):

    comparison_results = []

    # Get all available job roles
    roles = get_available_roles()

    # Compare resume with every role
    for role in roles:

        # Get job description
        job_description = get_job_description(role)

        # Extract required skills
        job_skills = extract_skills(job_description)

        # Calculate match
        result = match_resume_with_job(
            resume_skills,
            job_skills
        )

        # Store comparison result
        comparison_results.append({
            "job_role": role,
            "match_percentage": result["match_percentage"],
            "matched_skills": result["matched_skills"],
            "missing_skills": result["missing_skills"]
        })

    # Sort roles by match percentage
    comparison_results.sort(
        key=lambda x: x["match_percentage"],
        reverse=True
    )

    return comparison_results
