
from resume_processor.job_matcher import (
    match_resume_with_job,
    interpret_match_score
)


def test_perfect_match():
    result = match_resume_with_job(
        ["Python", "SQL", "Java"],
        ["Python", "SQL", "Java"]
    )

    assert result["match_percentage"] == 100
    assert result["matched_skills"] == ["java", "python", "sql"]
    assert result["missing_skills"] == []


def test_partial_match():
    result = match_resume_with_job(
        ["Python", "SQL"],
        ["Python", "SQL", "Excel", "Java"]
    )

    assert result["match_percentage"] == 50
    assert result["matched_skills"] == ["python", "sql"]
    assert result["missing_skills"] == ["excel", "java"]


def test_zero_match():
    result = match_resume_with_job(
        ["Java"],
        ["Python", "SQL"]
    )

    assert result["match_percentage"] == 0
    assert result["matched_skills"] == []
    assert result["missing_skills"] == ["python", "sql"]


def test_case_insensitive_matching():
    result = match_resume_with_job(
        ["PYTHON", "Sql"],
        ["python", "SQL"]
    )

    assert result["match_percentage"] == 100


def test_empty_job_skills():
    result = match_resume_with_job(
        ["Python", "Java"],
        []
    )

    assert result["match_percentage"] == 0
    assert result["matched_skills"] == []
    assert result["missing_skills"] == []


def test_empty_resume_skills():
    result = match_resume_with_job(
        [],
        ["Python", "SQL"]
    )

    assert result["match_percentage"] == 0
    assert result["missing_skills"] == ["python", "sql"]


def test_strong_match_interpretation():
    assert interpret_match_score(85) == "Strong Match"


def test_moderate_match_interpretation():
    assert interpret_match_score(65) == "Moderate Match"


def test_low_match_interpretation():
    assert interpret_match_score(45) == "Low Match"


def test_very_low_match_interpretation():
    assert interpret_match_score(20) == "Very Low Match"


def test_match_score_boundaries():
    assert interpret_match_score(80) == "Strong Match"
    assert interpret_match_score(60) == "Moderate Match"
    assert interpret_match_score(40) == "Low Match"
    assert interpret_match_score(39) == "Very Low Match"
