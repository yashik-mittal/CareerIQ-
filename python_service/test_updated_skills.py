
from resume_processor.skill_extractor import extract_skills


sample_text = """
I have knowledge of Java, Python, OOP,
Data Structures, Algorithms, SQL, MySQL,
JDBC, Spring Boot, Statistics, Pandas,
NumPy, Machine Learning, Deep Learning,
Power BI, Excel, Git and GitHub.
"""


skills = extract_skills(sample_text)


print("\nEXTRACTED TECHNICAL SKILLS")
print("--------------------------")

for skill in skills:
    print(skill)


print("\nTOTAL SKILLS:", len(skills))
