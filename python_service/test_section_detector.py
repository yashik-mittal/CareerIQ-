
from resume_processor.section_detector import (
    detect_resume_sections,
    normalize_heading
)


def test_detect_education_section():
    result = detect_resume_sections(
        "Education\nBachelor of Technology"
    )

    assert "Education" in result
    assert "Bachelor of Technology" in result["Education"]


def test_detect_technical_skills_section():
    result = detect_resume_sections(
        "Technical Skills\nPython, Java, SQL"
    )

    assert result["Technical Skills"] == "Python, Java, SQL"


def test_detect_work_experience_section():
    result = detect_resume_sections(
        "Work Experience\nSoftware Developer"
    )

    assert "Software Developer" in result["Work Experience"]


def test_detect_projects_section():
    result = detect_resume_sections(
        "Projects\nCareer Intelligence Platform"
    )

    assert result["Projects"] == "Career Intelligence Platform"


def test_detect_certifications_section():
    result = detect_resume_sections(
        "Certifications\nPython Certification"
    )

    assert result["Certifications"] == "Python Certification"


def test_detect_achievements_section():
    result = detect_resume_sections(
        "Achievements\nHackathon Winner"
    )

    assert result["Achievements"] == "Hackathon Winner"


def test_heading_alias():
    result = detect_resume_sections(
        "Academic Background\nComputer Science"
    )

    assert "Education" in result


def test_numbered_heading():
    result = detect_resume_sections(
        "1. Education\nB.Tech"
    )

    assert "Education" in result


def test_heading_with_colon():
    result = detect_resume_sections(
        "Technical Skills:\nPython"
    )

    assert "Technical Skills" in result


def test_normalize_heading():
    result = normalize_heading("  1. Technical Skills:  ")

    assert result == "technical skills"


def test_multiple_sections():
    text = """
Education
B.Tech

Technical Skills
Python, Java

Projects
CareerIQ
"""

    result = detect_resume_sections(text)

    assert len(result) == 3
    assert "Education" in result
    assert "Technical Skills" in result
    assert "Projects" in result


def test_empty_text():
    result = detect_resume_sections("")

    assert result == {}


def test_unrecognized_heading():
    result = detect_resume_sections(
        "Personal Information\nName: Student"
    )

    assert result == {}


def test_section_content_preserved():
    text = """Projects
Project One
Project Two"""

    result = detect_resume_sections(text)

    assert result["Projects"] == "Project One\nProject Two"
