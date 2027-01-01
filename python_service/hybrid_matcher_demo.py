
from resume_processor.extractor import extract_text_from_pdf

from resume_processor.skill_extractor import extract_skills

from resume_processor.job_config import get_job_description

from resume_processor.hybrid_matcher import calculate_hybrid_match


# STEP 1: Extract resume text
resume_path = "datasets/sample_resume.pdf"

resume_text = extract_text_from_pdf(resume_path)


# STEP 2: Extract resume skills
resume_skills = extract_skills(resume_text)


# STEP 3: Select job role
selected_role = "Data Analyst"

job_description = get_job_description(selected_role)


# STEP 4: Extract required job skills
job_skills = extract_skills(job_description)


# STEP 5: Calculate hybrid matching
result = calculate_hybrid_match(
    resume_text,
    resume_skills,
    job_description,
    job_skills
)


# STEP 6: Display results
print("\n========== HYBRID MATCHING REPORT ==========")

print("\nSelected Job Role:", selected_role)

print("\nSkill Matching Score:", result["skill_score"], "%")

print("Semantic Matching Score:", result["semantic_score"], "%")

print("\nFinal Matching Score:", result["final_score"], "%")

print("Match Category:", result["category"])

print("\nMatched Skills:")

print(result["matched_skills"])

print("\nMissing Skills:")

print(result["missing_skills"])
