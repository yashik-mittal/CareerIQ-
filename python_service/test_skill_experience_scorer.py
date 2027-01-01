
from resume_processor.skill_experience_scorer import (
    calculate_skill_experience_scores
)


def test_practical_usage_score():
    skills = [{
        "skill": "Python",
        "context": "Practical Usage",
        "evidence": "Built a project using Python"
    }]

    result = calculate_skill_experience_scores(skills)

    assert result[0]["experience_score"] == 100


def test_learning_interest_score():
    skills = [{
        "skill": "Machine Learning",
        "context": "Learning Interest",
        "evidence": "Currently learning ML"
    }]

    result = calculate_skill_experience_scores(skills)

    assert result[0]["experience_score"] == 40


def test_mentioned_in_resume_score():
    skills = [{
        "skill": "Java",
        "context": "Mentioned in Resume",
        "evidence": "Java listed in resume"
    }]

    result = calculate_skill_experience_scores(skills)

    assert result[0]["experience_score"] == 60


def test_unknown_context_score():
    skills = [{
        "skill": "Docker",
        "context": "Unknown",
        "evidence": "Docker mentioned"
    }]

    result = calculate_skill_experience_scores(skills)

    assert result[0]["experience_score"] == 0


def test_empty_skill_context():
    result = calculate_skill_experience_scores([])

    assert result == []


def test_multiple_skills():
    skills = [
        {
            "skill": "Python",
            "context": "Practical Usage",
            "evidence": "Built a Python project"
        },
        {
            "skill": "Java",
            "context": "Mentioned in Resume",
            "evidence": "Java listed"
        },
        {
            "skill": "ML",
            "context": "Learning Interest",
            "evidence": "Learning ML"
        }
    ]

    result = calculate_skill_experience_scores(skills)

    assert len(result) == 3
    assert [item["experience_score"] for item in result] == [
        100, 60, 40
    ]


def test_output_structure():
    skills = [{
        "skill": "Python",
        "context": "Practical Usage",
        "evidence": "Developed an application"
    }]

    result = calculate_skill_experience_scores(skills)

    required_fields = {
        "skill",
        "context",
        "experience_score",
        "evidence"
    }

    assert required_fields.issubset(result[0].keys())


def test_skill_name_preserved():
    skills = [{
        "skill": "Pandas",
        "context": "Practical Usage",
        "evidence": "Data analysis project"
    }]

    result = calculate_skill_experience_scores(skills)

    assert result[0]["skill"] == "Pandas"


def test_evidence_preserved():
    evidence = "Created a dashboard using Power BI"

    skills = [{
        "skill": "Power BI",
        "context": "Practical Usage",
        "evidence": evidence
    }]

    result = calculate_skill_experience_scores(skills)

    assert result[0]["evidence"] == evidence
