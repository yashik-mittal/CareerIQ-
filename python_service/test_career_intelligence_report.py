
from resume_processor.career_intelligence_report import (
    generate_career_intelligence_report
)


resume_path = "datasets/sample_resume.pdf"

report = generate_career_intelligence_report(resume_path)


print("\n==========================================")
print("       CAREER INTELLIGENCE REPORT")
print("==========================================")


# 1. Candidate Skills
print("\nCANDIDATE SKILLS")
print("------------------------------------------")

for skill in report["candidate_skills"]:
    print("-", skill)


# 2. Career Recommendations
print("\nCAREER ROLE RANKINGS")
print("------------------------------------------")

for index, role in enumerate(
    report["career_recommendations"], start=1
):
    print(f"\nRank {index}")
    print("Role:", role["job_role"])
    print("Match Score:", role["final_score"], "%")
    print("Category:", role["category"])
    print("Matched Skills:", role["matched_skills"])
    print("Missing Skills:", role["missing_skills"])


# 3. Best Career Match
best_match = report["best_match"]

print("\nBEST CAREER MATCH")
print("------------------------------------------")

if best_match:
    print("Recommended Role:", best_match["job_role"])
    print("Final Match Score:", best_match["final_score"], "%")
    print("Match Category:", best_match["category"])
else:
    print("No suitable career role was found.")


# 4. Skill Gap Analysis
skill_gap = report["skill_gap_analysis"]

print("\nSKILL GAP ANALYSIS")
print("------------------------------------------")

print("Total Missing Skills:", skill_gap["total_missing_skills"])


# 5. Personalized Learning Plan
print("\nPERSONALIZED LEARNING PLAN")
print("------------------------------------------")

for priority in ["high_priority", "medium_priority", "low_priority"]:

    print("\n", priority.replace("_", " ").upper())

    for item in skill_gap[priority]:
        print("\nSkill:", item["skill"])
        print("Topics:", item["topics"])
        print("Duration:", item["duration"])


print("\n==========================================")
print("       REPORT GENERATED SUCCESSFULLY")
print("==========================================")
