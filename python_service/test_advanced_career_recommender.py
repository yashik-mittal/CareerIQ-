
from resume_processor.extractor import extract_text_from_pdf
from resume_processor.skill_extractor import extract_skills
from resume_processor.career_recommender import recommend_career


resume_path = "datasets/sample_resume.pdf"

resume_text = extract_text_from_pdf(resume_path)

resume_skills = extract_skills(resume_text)


result = recommend_career(
    resume_text,
    resume_skills
)


print("\n========================================")
print("       ADVANCED CAREER RECOMMENDATIONS")
print("========================================")


for index, role in enumerate(
    result["recommendations"],
    start=1
):

    print("\nRANK:", index)

    print("JOB ROLE:", role["job_role"])

    print("FINAL MATCH:", role["final_score"], "%")

    print("SKILL MATCH:", role["skill_score"], "%")

    print("TF-IDF MATCH:", role["semantic_score"], "%")

    print("CONTEXT MATCH:", role["context_score"], "%")

    print("CATEGORY:", role["category"])

    print("MATCHED SKILLS:", role["matched_skills"])

    print("MISSING SKILLS:", role["missing_skills"])


print("\n========================================")
print("             BEST CAREER MATCH")
print("========================================")


best_match = result["best_match"]

if best_match:

    print("Recommended Role:", best_match["job_role"])

    print("Final Score:", best_match["final_score"], "%")

    print("Category:", best_match["category"])

else:

    print("No career roles available.")


print("\n========================================")
print("       ANALYSIS COMPLETED")
print("========================================")
