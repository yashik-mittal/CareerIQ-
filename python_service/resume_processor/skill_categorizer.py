
# Skill categories
SKILL_CATEGORIES = {

    "Programming Languages": [
        "Python",
        "Java",
        "JavaScript",
        "C",
        "C++"
    ],

    "Programming Concepts": [
        "OOP",
        "Object Oriented Programming",
        "Data Structures",
        "Algorithms",
        "Problem Solving"
    ],

    "Databases": [
        "SQL",
        "MySQL",
        "MongoDB",
        "PostgreSQL",
        "JDBC"
    ],

    "Data Science & AI": [
        "Pandas",
        "NumPy",
        "Matplotlib",
        "Seaborn",
        "Statistics",
        "Data Analysis",
        "Data Visualization",
        "Artificial Intelligence",
        "Machine Learning",
        "Deep Learning",
        "Scikit-learn",
        "Natural Language Processing"
    ],

    "Visualization & BI": [
        "Power BI",
        "Tableau",
        "Excel"
    ],

    "Frameworks": [
        "Spring Boot",
        "Hibernate",
        "React",
        "Node.js",
        "FastAPI",
        "Flask"
    ],

    "Development Tools": [
        "Git",
        "GitHub",
        "Docker",
        "Linux"
    ],

    "Web Technologies": [
        "HTML",
        "CSS"
    ]
}


def categorize_skills(extracted_skills):

    categorized_skills = {
        category: []
        for category in SKILL_CATEGORIES
    }

    categorized_skills["Other Skills"] = []

    # Create a lookup dictionary for faster categorization
    skill_lookup = {}

    for category, skills in SKILL_CATEGORIES.items():

        for skill in skills:

            skill_lookup[skill.lower()] = category

    # Categorize extracted skills
    for skill in extracted_skills:

        category = skill_lookup.get(skill.lower())

        if category:
            categorized_skills[category].append(skill)

        else:
            categorized_skills["Other Skills"].append(skill)

    # Remove empty categories
    categorized_skills = {
        category: skills
        for category, skills in categorized_skills.items()
        if skills
    }

    return categorized_skills
