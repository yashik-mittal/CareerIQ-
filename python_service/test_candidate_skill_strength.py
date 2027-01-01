
from resume_processor.candidate_skill_strength import (
    calculate_candidate_skill_strength
)


skill_context = [
    {
        "skill": "Python",
        "context": "Practical Usage",
        "evidence": "Developed a project using Python"
    },
    {
        "skill": "Machine Learning",
        "context": "Learning Interest",
        "evidence": "Currently learning Machine Learning"
    },
    {
        "skill": "Java",
        "context": "Mentioned in Resume",
        "evidence": "Technical Skills: Java"
    },
    {
        "skill": "Pandas",
        "context": "Practical Usage",
        "evidence": "Built a project using Pandas"
    }
]


result = calculate_candidate_skill_strength(skill_context)


print("\n========== CANDIDATE SKILL STRENGTH ==========")

print("\nOverall Skill Strength:",
      result["overall_strength"], "%")

print("Total Skills:", result["total_skills"])

print("\nSTRONG SKILLS:")
print(result["strong_skills"])

print("\nDEVELOPING SKILLS:")
print(result["developing_skills"])

print("\nBASIC SKILLS:")
print(result["basic_skills"])

print("\nINDIVIDUAL SKILL SCORES:")

for item in result["scored_skills"]:

    print(
        item["skill"],
        ":", item["experience_score"],
        "%"
    )
