
from resume_processor.skill_extractor import extract_skills

from resume_processor.skill_categorizer import categorize_skills

from resume_processor.skill_statistics import generate_skill_statistics


sample_text = """
I know Java, Python, OOP, Data Structures,
SQL, MySQL, Pandas, NumPy, Machine Learning,
Power BI, Excel, Spring Boot, React, Git and Docker.
"""


# STEP 1: Extract skills
skills = extract_skills(sample_text)


# STEP 2: Categorize skills
categorized_skills = categorize_skills(skills)


# STEP 3: Generate statistics
statistics = generate_skill_statistics(categorized_skills)


# STEP 4: Display statistics
print("\n========== CANDIDATE SKILL STATISTICS ==========")

print("\nTotal Skills:", statistics["total_skills"])

print("\nCategory-wise Skill Count:")

for category, count in statistics["category_counts"].items():

    print(category, ":", count)


print("\nCategory-wise Percentage:")

for category, percentage in statistics["category_percentages"].items():

    print(category, ":", percentage, "%")


print("\nStrongest Skill Category:")

print(statistics["strongest_category"])
