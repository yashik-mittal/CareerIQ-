
from resume_processor.skill_extractor import extract_skills

from resume_processor.skill_categorizer import categorize_skills


sample_text = """
I know Java, Python, OOP, Data Structures,
Algorithms, SQL, MySQL, Pandas, NumPy,
Machine Learning, Power BI, Excel,
Spring Boot, React, Git and Docker.
"""


# Step 1: Extract skills
skills = extract_skills(sample_text)


# Step 2: Categorize skills
categorized_skills = categorize_skills(skills)


# Step 3: Display results
print("\n========== SKILL CATEGORIZATION ==========")

for category, category_skills in categorized_skills.items():

    print("\n", category)

    for skill in category_skills:
        print(" -", skill)


# Step 4: Count total skills
total_skills = sum(
    len(category_skills)
    for category_skills in categorized_skills.values()
)

print("\nTOTAL EXTRACTED SKILLS:", len(skills))
print("TOTAL CATEGORIZED SKILLS:", total_skills)
