
from resume_processor.extractor import extract_text_from_pdf

from resume_processor.text_preprocessor import clean_resume_text

from resume_processor.section_detector import detect_resume_sections

from resume_processor.advanced_skill_analyzer import analyze_skills_by_section


# STEP 1: Extract resume text
resume_path = "datasets/sample_resume.pdf"

resume_text = extract_text_from_pdf(resume_path)


# STEP 2: Clean resume text
cleaned_text = clean_resume_text(resume_text)


# STEP 3: Detect sections
sections = detect_resume_sections(cleaned_text)


# STEP 4: Analyze skills section-wise
result = analyze_skills_by_section(sections)


# STEP 5: Display section-wise skills
print("\n========== SECTION-WISE SKILL ANALYSIS ==========")

for section, skills in result["section_wise_skills"].items():

    print("\nSECTION:", section)

    print("Skills:", skills)


# STEP 6: Display all unique skills
print("\n========== COMPLETE SKILL PROFILE ==========")

print("All Skills:", result["all_skills"])

print("Total Unique Skills:", result["total_unique_skills"])
