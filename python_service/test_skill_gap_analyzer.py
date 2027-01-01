
from resume_processor.skill_gap_analyzer import analyze_skill_gaps


# Sample missing skills
missing_skills = [
    "Excel",
    "Power BI",
    "Seaborn",
    "Tableau"
]


# STEP 1: Analyze skill gaps
result = analyze_skill_gaps(missing_skills)


# STEP 2: Display total missing skills
print("\n========== SKILL GAP ANALYSIS ==========")

print(
    "Total Missing Skills:",
    result["total_missing_skills"]
)


# STEP 3: Display high-priority skills
print("\nHIGH PRIORITY SKILLS")

for skill in result["high_priority"]:

    print("\nSkill:", skill["skill"])

    print("Topics:", skill["topics"])

    print("Duration:", skill["duration"])


# STEP 4: Display medium-priority skills
print("\nMEDIUM PRIORITY SKILLS")

for skill in result["medium_priority"]:

    print("\nSkill:", skill["skill"])

    print("Topics:", skill["topics"])

    print("Duration:", skill["duration"])


# STEP 5: Display low-priority skills
print("\nLOW PRIORITY SKILLS")

for skill in result["low_priority"]:

    print("\nSkill:", skill["skill"])

    print("Topics:", skill["topics"])

    print("Duration:", skill["duration"])


# STEP 6: Display complete learning plan
print("\n========== COMPLETE LEARNING PLAN ==========")

print(result["learning_plan"])
