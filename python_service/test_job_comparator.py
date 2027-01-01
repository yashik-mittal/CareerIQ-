
from resume_processor.extractor import extract_text_from_pdf

from resume_processor.skill_extractor import extract_skills

from resume_processor.job_comparator import compare_all_job_roles


# STEP 1: Extract resume text
resume_path = "datasets/sample_resume.pdf"

resume_text = extract_text_from_pdf(resume_path)


# STEP 2: Extract resume skills
resume_skills = extract_skills(resume_text)

print("\nCANDIDATE SKILLS:")
print(resume_skills)


# STEP 3: Compare all job roles
comparison_results = compare_all_job_roles(resume_skills)


# STEP 4: Display comparison report
print("\n========== JOB ROLE COMPARISON ==========")

for index, result in enumerate(comparison_results, start=1):

    print("\nRank:", index)

    print("Job Role:", result["job_role"])

    print(
        "Match Percentage:",
        result["match_percentage"],
        "%"
    )

    print("Matched Skills:", result["matched_skills"])

    print("Missing Skills:", result["missing_skills"])


# STEP 5: Display best matching role
if comparison_results:

    best_match = comparison_results[0]

    print("\n========== BEST JOB MATCH ==========")

    print("Recommended Role:", best_match["job_role"])

    print(
        "Match Percentage:",
        best_match["match_percentage"],
        "%"
    )
