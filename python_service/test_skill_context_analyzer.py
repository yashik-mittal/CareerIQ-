
from resume_processor.skill_context_analyzer import analyze_skill_context


def test_practical_usage_context():
    result = analyze_skill_context(
        "Developed a project using Python.",
        ["Python"]
    )

    assert result[0]["context"] == "Practical Usage"


def test_learning_interest_context():
    result = analyze_skill_context(
        "Currently learning Machine Learning.",
        ["Machine Learning"]
    )

    assert result[0]["context"] == "Learning Interest"


def test_mentioned_in_resume_context():
    result = analyze_skill_context(
        "Python is listed in my technical skills.",
        ["Python"]
    )

    assert result[0]["context"] == "Mentioned in Resume"


def test_multiple_skills():
    text = """
    Developed a project using Python.
    Currently learning Java.
    SQL is listed in my resume.
    """

    result = analyze_skill_context(
        text,
        ["Python", "Java", "SQL"]
    )

    assert len(result) == 3
    assert result[0]["context"] == "Practical Usage"
    assert result[1]["context"] == "Learning Interest"
    assert result[2]["context"] == "Mentioned in Resume"


def test_empty_text():
    result = analyze_skill_context("", ["Python"])

    assert len(result) == 1
    assert result[0]["context"] == "Mentioned in Resume"
    assert result[0]["evidence"] == ""


def test_empty_skills():
    result = analyze_skill_context(
        "Developed a Python project.",
        []
    )

    assert result == []


def test_case_insensitive_matching():
    result = analyze_skill_context(
        "DEVELOPED A PROJECT USING PYTHON.",
        ["Python"]
    )

    assert result[0]["context"] == "Practical Usage"


def test_evidence_sentence_captured():
    text = "Developed a dashboard using Power BI."

    result = analyze_skill_context(text, ["Power BI"])

    assert result[0]["evidence"] == (
        "developed a dashboard using power bi."
    )


def test_experience_takes_priority_over_learning():
    text = """
    Currently learning Python.
    Developed a project using Python.
    """

    result = analyze_skill_context(text, ["Python"])

    assert result[0]["context"] == "Practical Usage"


def test_worked_with_keyword():
    result = analyze_skill_context(
        "Worked with Pandas for data analysis.",
        ["Pandas"]
    )

    assert result[0]["context"] == "Practical Usage"


def test_learning_keyword():
    result = analyze_skill_context(
        "Interested in learning Java.",
        ["Java"]
    )

    assert result[0]["context"] == "Learning Interest"
