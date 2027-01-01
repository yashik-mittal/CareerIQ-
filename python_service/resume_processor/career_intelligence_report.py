
from resume_processor.extractor import extract_text_from_pdf
from resume_processor.skill_extractor import extract_skills
from resume_processor.career_recommender import recommend_career
from resume_processor.skill_gap_analyzer import analyze_skill_gaps


def generate_career_intelligence_report(resume_path):

    # STEP 1: Extract resume text
    resume_text = extract_text_from_pdf(resume_path)

    # STEP 2: Extract candidate skills
    resume_skills = extract_skills(resume_text)

    # STEP 3: Recommend suitable career roles
    career_result = recommend_career(resume_text, resume_skills)

    recommendations = career_result["recommendations"]
    best_match = career_result["best_match"]

    # STEP 4: Analyze skill gaps for the best-matched role
    if best_match:
        missing_skills = best_match["missing_skills"]
        skill_gap_analysis = analyze_skill_gaps(missing_skills)
    else:
        skill_gap_analysis = analyze_skill_gaps([])

    # STEP 5: Generate the complete report
    report = {
        "candidate_skills": resume_skills,
        "career_recommendations": recommendations,
        "best_match": best_match,
        "skill_gap_analysis": skill_gap_analysis
    }

    return report
