
import spacy
from spacy.matcher import PhraseMatcher


# Load blank English NLP model
nlp = spacy.blank("en")

# Create PhraseMatcher
matcher = PhraseMatcher(nlp.vocab, attr="LOWER")


# Technical skills database
SKILLS = [

    # Programming Languages
    "Python",
    "Java",
    "JavaScript",
    "C++",
    "C",

    # Programming Concepts
    "OOP",
    "Object Oriented Programming",
    "Data Structures",
    "Algorithms",
    "Problem Solving",

    # Databases
    "SQL",
    "MySQL",
    "MongoDB",
    "PostgreSQL",
    "JDBC",

    # Data Science
    "Pandas",
    "NumPy",
    "Matplotlib",
    "Seaborn",
    "Statistics",
    "Data Analysis",
    "Data Visualization",

    # AI and Machine Learning
    "Artificial Intelligence",
    "Machine Learning",
    "Deep Learning",
    "Scikit-learn",
    "Natural Language Processing",

    # Data Visualization Tools
    "Power BI",
    "Tableau",
    "Excel",

    # Java Frameworks
    "Spring Boot",
    "Hibernate",

    # Web Development
    "HTML",
    "CSS",
    "React",
    "Node.js",
    "FastAPI",
    "Flask",

    # Development Tools
    "Git",
    "GitHub",
    "Docker",
    "Linux"
]


# Convert skills into spaCy patterns
patterns = [nlp.make_doc(skill) for skill in SKILLS]

matcher.add("SKILLS", patterns)


def extract_skills(text):

    doc = nlp(text)

    matches = matcher(doc)

    extracted_skills = set()

    for match_id, start, end in matches:

        skill = doc[start:end].text

        extracted_skills.add(skill)

    return sorted(extracted_skills, key=str.lower)
