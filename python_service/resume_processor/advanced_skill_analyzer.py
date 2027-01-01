
from resume_processor.skill_extractor import extract_skills


def analyze_skills_by_section(sections):

    # Sections where we want to search for skills
    target_sections = [
        "Technical Skills",
        "Projects",
        "Work Experience"
    ]

    # Store skills found in each section
    section_skill_results = {}

    # Store all unique skills
    all_skills = set()

    for section in target_sections:

        # Get section content
        section_text = sections.get(section, "")

        # Extract skills from section
        extracted_skills = extract_skills(section_text)

        # Store section-wise skills
        section_skill_results[section] = extracted_skills

        # Add skills to overall collection
        all_skills.update(extracted_skills)

    # Convert unique skills into sorted list
    all_skills = sorted(all_skills, key=str.lower)

    return {

        "section_wise_skills": section_skill_results,

        "all_skills": all_skills,

        "total_unique_skills": len(all_skills)

    }
