
from resume_processor.advanced_resume_analyzer import analyze_resume


resume_path = "datasets/sample_resume.pdf"

result = analyze_resume(resume_path)


print("\n========================================")
print("       ADVANCED RESUME ANALYSIS")
print("========================================")

print("\nALL EXTRACTED SKILLS:")
print(result["all_skills"])

print("\nSKILL STATISTICS:")
print(result["statistics"])


print("\n========================================")
print("       SKILL CONTEXT ANALYSIS")
print("========================================")

for item in result["skill_context"]:

    print("\nSkill:", item["skill"])
    print("Context:", item["context"])
    print("Evidence:", item["evidence"])


print("\n========================================")
print("       CANDIDATE SKILL STRENGTH")
print("========================================")

strength = result["skill_strength"]

print("\nOverall Skill Strength:",
      strength["overall_strength"], "%")

print("Total Skills:", strength["total_skills"])

print("\nSTRONG SKILLS:")
print(strength["strong_skills"])

print("\nDEVELOPING SKILLS:")
print(strength["developing_skills"])

print("\nBASIC SKILLS:")
print(strength["basic_skills"])


print("\nINDIVIDUAL SKILL SCORES:")

for item in strength["scored_skills"]:

    print(
        item["skill"],
        "-",
        item["experience_score"],
        "%"
    )


print("\n========================================")
print("       ANALYSIS COMPLETED")
print("========================================")
