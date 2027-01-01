
from resume_processor.extractor import extract_text_from_pdf
from resume_processor.text_preprocessor import clean_resume_text
from resume_processor.section_detector import detect_resume_sections
from resume_processor.advanced_skill_analyzer import analyze_skills_by_section
from resume_processor.skill_categorizer import categorize_skills
from resume_processor.skill_statistics import generate_skill_statistics
from resume_processor.skill_context_analyzer import analyze_skill_context
from resume_processor.candidate_skill_strength import (
    calculate_candidate_skill_strength
)


def analyze_resume(resume_path):

    # STEP 1: Extract resume text
    resume_text = extract_text_from_pdf(resume_path)

    # STEP 2: Clean resume text
    cleaned_text = clean_resume_text(resume_text)

    # STEP 3: Detect resume sections
    detected_sections = detect_resume_sections(cleaned_text)

    # STEP 4: Analyze skills section-wise
    skill_analysis = analyze_skills_by_section(detected_sections)

    section_wise_skills = skill_analysis["section_wise_skills"]
    all_skills = skill_analysis["all_skills"]

    # STEP 5: Categorize skills
    categorized_skills = categorize_skills(all_skills)

    # STEP 6: Generate skill statistics
    statistics = generate_skill_statistics(categorized_skills)

    # STEP 7: Analyze skill context
    skill_context = analyze_skill_context(
        cleaned_text,
        all_skills
    )

    # STEP 8: Calculate candidate skill strength
    skill_strength = calculate_candidate_skill_strength(
        skill_context
    )

    # STEP 9: Return complete analysis
    return {
        "resume_text": cleaned_text,
        "detected_sections": detected_sections,
        "section_wise_skills": section_wise_skills,
        "all_skills": all_skills,
        "categorized_skills": categorized_skills,
        "statistics": statistics,
        "skill_context": skill_context,
        "skill_strength": skill_strength
    }
