
from resume_processor.skill_context_analyzer import analyze_skill_context

resume_text = """
Developed a data analysis project using Python and Pandas.

Currently learning Machine Learning.

Built a dashboard using Power BI.

Interested in learning Java.
"""

skills = [
    "Python",
    "Pandas",
    "Machine Learning",
    "Power BI",
    "Java"
]

result = analyze_skill_context(resume_text, skills)

print("\n========== SKILL CONTEXT ANALYSIS ==========")

for item in result:

    print("\nSkill:", item["skill"])
    print("Context:", item["context"])
    print("Evidence:", item["evidence"])
