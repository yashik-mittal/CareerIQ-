
from resume_processor.skill_experience_scorer import (
    calculate_skill_experience_scores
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
    }
]

result = calculate_skill_experience_scores(skill_context)

print("\n========== SKILL EXPERIENCE SCORES ==========")

for item in result:

    print("\nSkill:", item["skill"])
    print("Context:", item["context"])
    print("Experience Score:", item["experience_score"])
    print("Evidence:", item["evidence"])
