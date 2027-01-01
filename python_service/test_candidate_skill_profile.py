
from resume_processor.candidate_skill_profile import generate_candidate_skill_profile


# Resume PDF path
resume_path = "datasets/sample_resume.pdf"


# Generate candidate skill profile
profile = generate_candidate_skill_profile(resume_path)


print("\n========== CANDIDATE SKILL PROFILE ==========")


# Display extracted skills
print("\nEXTRACTED SKILLS:")

print(profile["extracted_skills"])


# Display categorized skills
print("\nCATEGORIZED SKILLS:")

for category, skills in profile["categorized_skills"].items():

    print("\n", category)

    for skill in skills:
        print(" -", skill)


# Display statistics
statistics = profile["statistics"]

print("\n========== SKILL STATISTICS ==========")

print("\nTotal Skills:", statistics["total_skills"])

print("\nCategory Counts:")

for category, count in statistics["category_counts"].items():

    print(category, ":", count)


print("\nCategory Percentages:")

for category, percentage in statistics["category_percentages"].items():

    print(category, ":", percentage, "%")


print("\nStrongest Category:")

print(statistics["strongest_category"])
