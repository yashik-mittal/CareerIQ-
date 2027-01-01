
from resume_processor.skill_extractor import extract_skills

from resume_processor.skill_categorizer import categorize_skills


def analyze_resume_skills(sections):

    # Get Technical Skills section
    technical_text = sections.get("Technical Skills", "")

    # If section is missing, return empty results
    if not technical_text.strip():

        return {
            "skills": [],
            "categorized_skills": {},
            "total_skills": 0,
            "section_found": False
        }

    # Extract skills only from Technical Skills section
    extracted_skills = extract_skills(technical_text)

    # Categorize extracted skills
    categorized_skills = categorize_skills(extracted_skills)

    # Count total skills
    total_skills = len(extracted_skills)

    return {

        "skills": extracted_skills,

        "categorized_skills": categorized_skills,

        "total_skills": total_skills,

        "section_found": True

    }
