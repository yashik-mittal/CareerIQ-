
from resume_processor.extractor import extract_text_from_pdf

from resume_processor.text_preprocessor import clean_resume_text

from resume_processor.section_detector import detect_resume_sections

from resume_processor.resume_skill_analyzer import analyze_resume_skills


# STEP 1: Extract resume text
resume_path = "datasets/sample_resume.pdf"

resume_text = extract_text_from_pdf(resume_path)


# STEP 2: Clean resume text
cleaned_text = clean_resume_text(resume_text)


# STEP 3: Detect resume sections
sections = detect_resume_sections(cleaned_text)


# STEP 4: Analyze Technical Skills section
result = analyze_resume_skills(sections)


# STEP 5: Display results
print("\n========== RESUME SKILL ANALYSIS ==========")

print("\nTechnical Skills Section Found:")

print(result["section_found"])


print("\nExtracted Skills:")

print(result["skills"])


print("\nCategorized Skills:")

for category, skills in result["categorized_skills"].items():

    print("\n", category)

    print(skills)


print("\nTotal Technical Skills:")

print(result["total_skills"])
