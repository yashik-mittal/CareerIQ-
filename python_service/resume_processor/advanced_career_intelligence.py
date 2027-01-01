
from resume_processor.advanced_resume_analyzer import analyze_resume

from resume_processor.career_recommender import recommend_career

from resume_processor.skill_gap_analyzer import analyze_skill_gaps


def generate_advanced_career_intelligence(resume_path):

    # STEP 1: Analyze candidate resume
    resume_analysis = analyze_resume(resume_path)

    resume_text = resume_analysis["resume_text"]

    resume_skills = resume_analysis["all_skills"]

    # STEP 2: Calculate career recommendations
    career_result = recommend_career(
        resume_text,
        resume_skills
    )

    recommendations = career_result["recommendations"]

    best_match = career_result["best_match"]

    # STEP 3: Analyze skill gaps for the best career match
    if best_match:

        missing_skills = best_match["missing_skills"]

        skill_gap_analysis = analyze_skill_gaps(
            missing_skills
        )

    else:

        skill_gap_analysis = analyze_skill_gaps([])

    # STEP 4: Generate complete report
    report = {

        "candidate_skills": resume_skills,

        "total_skills": len(resume_skills),

        "skill_statistics": resume_analysis["statistics"],

        "skill_context": resume_analysis["skill_context"],

        "skill_strength": resume_analysis["skill_strength"],

        "career_recommendations": recommendations,

        "best_match": best_match,

        "skill_gap_analysis": skill_gap_analysis

    }

    return report
