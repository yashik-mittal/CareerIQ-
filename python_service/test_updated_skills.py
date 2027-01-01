
from resume_processor.skill_extractor import extract_skills


SAMPLE_TEXT = """
I have knowledge of Java, Python, OOP,
Data Structures, Algorithms, SQL, MySQL,
JDBC, Spring Boot, Statistics, Pandas,
NumPy, Machine Learning, Deep Learning,
Power BI, Excel, Git and GitHub.
"""


def test_extract_skills_returns_list():
    skills = extract_skills(SAMPLE_TEXT)

    assert isinstance(skills, list)


def test_extract_skills_finds_common_skills():
    skills = [skill.lower() for skill in extract_skills(SAMPLE_TEXT)]

    assert "java" in skills
    assert "python" in skills
    assert "sql" in skills


def test_extract_skills_finds_data_science_skills():
    skills = [skill.lower() for skill in extract_skills(SAMPLE_TEXT)]

    assert "pandas" in skills
    assert "numpy" in skills


def test_extract_skills_handles_empty_text():
    skills = extract_skills("")

    assert isinstance(skills, list)
    assert len(skills) == 0
