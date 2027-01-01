
from resume_processor.extractor import extract_text_from_pdf

from resume_processor.skill_extractor import extract_skills

from resume_processor.career_recommender import recommend_career


# STEP 1: Extract resume text
resume_path = "datasets/sample_resume.pdf"

resume_text = extract_text_from_pdf(resume_path)


# STEP 2: Extract candidate skills
resume_skills = extract_skills(resume_text)


# STEP 3: Generate career recommendations
result = recommend_career(
    resume_text,
    resume_skills
)


# STEP 4: Display all recommendations
print("\n========== CAREER RECOMMENDATIONS ==========")

for index, recommendation in enumerate(
    result["recommendations"],
    start=1
):

    print("\nRANK:", index)

    print("Job Role:", recommendation["job_role"])

    print("Skill Score:", recommendation["skill_score"], "%")

    print("Semantic Score:", recommendation["semantic_score"], "%")

    print("Final Score:", recommendation["final_score"], "%")

    print("Category:", recommendation["category"])


# STEP 5: Display best match
best_match = result["best_match"]

if best_match:

    print("\n========== BEST CAREER MATCH ==========")

    print("Recommended Role:", best_match["job_role"])

    print("Match Score:", best_match["final_score"], "%")

    print("Matched Skills:", best_match["matched_skills"])

    print("Missing Skills:", best_match["missing_skills"])
