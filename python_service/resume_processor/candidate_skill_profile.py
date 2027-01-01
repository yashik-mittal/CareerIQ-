
from resume_processor.extractor import extract_text_from_pdf

from resume_processor.text_preprocessor import clean_resume_text

from resume_processor.skill_extractor import extract_skills

from resume_processor.skill_categorizer import categorize_skills

from resume_processor.skill_statistics import generate_skill_statistics


def generate_candidate_skill_profile(resume_path):

    # STEP 1: Extract resume text
    resume_text = extract_text_from_pdf(resume_path)

    # STEP 2: Clean extracted text
    cleaned_text = clean_resume_text(resume_text)

    # STEP 3: Extract technical skills
    extracted_skills = extract_skills(cleaned_text)

    # STEP 4: Categorize skills
    categorized_skills = categorize_skills(extracted_skills)

    # STEP 5: Generate skill statistics
    statistics = generate_skill_statistics(categorized_skills)

    # STEP 6: Create candidate profile
    candidate_profile = {

        "cleaned_text": cleaned_text,

        "extracted_skills": extracted_skills,

        "categorized_skills": categorized_skills,

        "statistics": statistics

    }

    return candidate_profile
