
import pytest

from resume_processor.job_role_analyzer import (
    analyze_skill_gap,
    JOB_ROLES
)


def test_data_analyst_skill_gap():
    result = analyze_skill_gap(
        ["Python", "SQL", "Pandas", "NumPy", "Matplotlib"],
        "Data Analyst"
    )

    assert result["job_role"] == "Data Analyst"
    assert "python" in result["matched_skills"]
    assert "excel" in result["missing_skills"]
    assert result["coverage_percentage"] == 55.56


def test_java_developer_skill_gap():
    result = analyze_skill_gap(
        ["Java", "SQL", "MySQL"],
        "Java Developer"
    )

    assert len(result["matched_skills"]) == 3
    assert "git" in result["missing_skills"]
    assert result["coverage_percentage"] == 50.00


def test_machine_learning_engineer_skill_gap():
    result = analyze_skill_gap(
        ["Python", "NumPy", "Pandas"],
        "Machine Learning Engineer"
    )

    assert len(result["matched_skills"]) == 3
    assert "deep learning" in result["missing_skills"]
    assert result["coverage_percentage"] == 42.86


def test_case_insensitive_skill_matching():
    result = analyze_skill_gap(
        ["PYTHON", "sql", "pandas"],
        "Data Analyst"
    )

    assert len(result["matched_skills"]) == 3


def test_all_skills_matched():
    result = analyze_skill_gap(
        JOB_ROLES["Java Developer"],
        "Java Developer"
    )

    assert result["missing_skills"] == []
    assert result["coverage_percentage"] == 100.00


def test_no_skills_matched():
    result = analyze_skill_gap(
        [],
        "Data Analyst"
    )

    assert result["matched_skills"] == []
    assert result["coverage_percentage"] == 0.00


def test_invalid_job_role():
    with pytest.raises(ValueError, match="Job role not available"):
        analyze_skill_gap(
            ["Python"],
            "Cybersecurity Analyst"
        )
