
from resume_processor.extractor import extract_text_from_pdf
from resume_processor.context_aware_matcher import (
    calculate_context_aware_match
)


resume_path = "datasets/sample_resume.pdf"

resume_text = extract_text_from_pdf(resume_path)


job_description = """
We are hiring a Data Analyst.

Required skills:
Python, SQL, Pandas, NumPy, Excel,
Power BI, Machine Learning, Java
"""


result = calculate_context_aware_match(
    resume_text,
    job_description
)


print("\n========================================")
print("       CONTEXT-AWARE JOB MATCH")
print("========================================")

print("\nREQUIRED SKILLS:")
print(result["required_skills"])

print("\nMATCHED SKILLS:")
print(result["matched_skills"])

print("\nMISSING SKILLS:")
print(result["missing_skills"])

print("\nINDIVIDUAL SKILL ANALYSIS:")

for item in result["skill_details"]:

    print("\nSkill:", item["skill"])
    print("Context:", item["context"])
    print("Score:", item["score"])
    print("Evidence:", item["evidence"])

print("\n========================================")
print("       CONTEXT MATCH SCORE")
print("========================================")

print(
    "Final Score:",
    result["context_match_score"],
    "%"
)
