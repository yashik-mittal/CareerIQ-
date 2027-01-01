
from resume_processor.advanced_career_intelligence import (
    generate_advanced_career_intelligence
)

from resume_processor.career_visualizer import (
    visualize_career_recommendations
)


resume_path = "datasets/sample_resume.pdf"

report = generate_advanced_career_intelligence(resume_path)


print("\n========================================")
print("       CAREER INTELLIGENCE PLATFORM")
print("========================================")


print("\nCANDIDATE SKILLS:")
print(report["candidate_skills"])

print("\nTOTAL SKILLS:")
print(report["total_skills"])


print("\nCANDIDATE SKILL STRENGTH:")
print(report["skill_strength"]["overall_strength"], "%")

print("\nSTRONG SKILLS:")
print(report["skill_strength"]["strong_skills"])

print("\nDEVELOPING SKILLS:")
print(report["skill_strength"]["developing_skills"])

print("\nBASIC SKILLS:")
print(report["skill_strength"]["basic_skills"])


print("\n========================================")
print("       CAREER RECOMMENDATIONS")
print("========================================")


for index, role in enumerate(
    report["career_recommendations"],
    start=1
):

    print("\nRank:", index)

    print("Job Role:", role["job_role"])

    print("Final Score:", role["final_score"], "%")

    print("Skill Score:", role["skill_score"], "%")

    print("TF-IDF Score:", role["semantic_score"], "%")

    print("Context Score:", role["context_score"], "%")

    print("Category:", role["category"])


print("\n========================================")
print("          BEST CAREER MATCH")
print("========================================")


best_match = report["best_match"]

if best_match:

    print("Recommended Role:", best_match["job_role"])

    print("Match Score:", best_match["final_score"], "%")

    print("Matched Skills:", best_match["matched_skills"])

    print("Missing Skills:", best_match["missing_skills"])

else:

    print("No career match available.")


print("\n========================================")
print("          SKILL GAP ANALYSIS")
print("========================================")


gap = report["skill_gap_analysis"]

print("Total Missing Skills:", gap["total_missing_skills"])

print("\nHIGH PRIORITY:")
for skill in gap["high_priority"]:
    print(skill["skill"], "-", skill["duration"])

print("\nMEDIUM PRIORITY:")
for skill in gap["medium_priority"]:
    print(skill["skill"], "-", skill["duration"])

print("\nLOW PRIORITY:")
for skill in gap["low_priority"]:
    print(skill["skill"], "-", skill["duration"])


print("\n========================================")
print("       PERSONALIZED LEARNING PLAN")
print("========================================")


for skill in gap["learning_plan"]:

    print("\nSkill:", skill["skill"])

    print("Priority:", skill["priority"])

    print("Topics:", skill["topics"])

    print("Duration:", skill["duration"])


print("\n========================================")
print("       GENERATING VISUALIZATIONS")
print("========================================")


visualize_career_recommendations(
    report["career_recommendations"]
)


print("\n========================================")
print("       ANALYSIS COMPLETED")
print("========================================")
