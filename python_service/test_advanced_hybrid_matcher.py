
from resume_processor.extractor import extract_text_from_pdf
from resume_processor.skill_extractor import extract_skills
from resume_processor.job_config import get_job_description
from resume_processor.advanced_hybrid_matcher import (
    calculate_advanced_hybrid_match
)


resume_path = "datasets/sample_resume.pdf"

resume_text = extract_text_from_pdf(resume_path)

resume_skills = extract_skills(resume_text)

job_description = get_job_description("Data Analyst")

job_skills = extract_skills(job_description)


result = calculate_advanced_hybrid_match(
    resume_text,
    resume_skills,
    job_description,
    job_skills
)


print("\n========================================")
print("       ADVANCED HYBRID MATCH REPORT")
print("========================================")

print("\nEXACT SKILL MATCH:", result["skill_score"], "%")

print("TF-IDF SIMILARITY:", result["semantic_score"], "%")

print("CONTEXT-AWARE MATCH:", result["context_score"], "%")

print("\nFINAL MATCH SCORE:", result["final_score"], "%")

print("\nMATCHED SKILLS:")
print(result["matched_skills"])

print("\nMISSING SKILLS:")
print(result["missing_skills"])

print("\nINDIVIDUAL SKILL CONTEXT:")

for item in result["skill_details"]:

    print(
        item["skill"],
        "|",
        item["context"],
        "|",
        item["score"]
    )


print("\n========================================")
print("       ANALYSIS COMPLETED")
print("========================================")
