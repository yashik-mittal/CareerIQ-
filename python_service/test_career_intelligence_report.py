
from unittest.mock import patch

from resume_processor.career_intelligence_report import (
    generate_career_intelligence_report
)


@patch("resume_processor.career_intelligence_report.analyze_skill_gaps")
@patch("resume_processor.career_intelligence_report.recommend_career")
@patch("resume_processor.career_intelligence_report.extract_skills")
@patch("resume_processor.career_intelligence_report.extract_text_from_pdf")
def test_complete_career_report(
    mock_extract_text,
    mock_extract_skills,
    mock_recommend,
    mock_skill_gaps
):
    mock_extract_text.return_value = "Python Java SQL"
    mock_extract_skills.return_value = ["Python", "Java", "SQL"]

    best_match = {
        "job_role": "Data Analyst",
        "missing_skills": ["Power BI"]
    }

    recommendations = [best_match]

    mock_recommend.return_value = {
        "recommendations": recommendations,
        "best_match": best_match
    }

    mock_skill_gaps.return_value = {
        "total_missing_skills": 1
    }

    result = generate_career_intelligence_report("sample.pdf")

    assert result["candidate_skills"] == ["Python", "Java", "SQL"]
    assert result["career_recommendations"] == recommendations
    assert result["best_match"] == best_match
    assert result["skill_gap_analysis"]["total_missing_skills"] == 1

    mock_extract_text.assert_called_once_with("sample.pdf")
    mock_extract_skills.assert_called_once_with("Python Java SQL")
    mock_recommend.assert_called_once_with(
        "Python Java SQL",
        ["Python", "Java", "SQL"]
    )
    mock_skill_gaps.assert_called_once_with(["Power BI"])


@patch("resume_processor.career_intelligence_report.analyze_skill_gaps")
@patch("resume_processor.career_intelligence_report.recommend_career")
@patch("resume_processor.career_intelligence_report.extract_skills")
@patch("resume_processor.career_intelligence_report.extract_text_from_pdf")
def test_report_without_best_match(
    mock_extract_text,
    mock_extract_skills,
    mock_recommend,
    mock_skill_gaps
):
    mock_extract_text.return_value = "Some resume text"
    mock_extract_skills.return_value = ["Python"]

    mock_recommend.return_value = {
        "recommendations": [],
        "best_match": None
    }

    mock_skill_gaps.return_value = {
        "total_missing_skills": 0
    }

    result = generate_career_intelligence_report("sample.pdf")

    assert result["best_match"] is None
    assert result["career_recommendations"] == []

    mock_skill_gaps.assert_called_once_with([])


@patch("resume_processor.career_intelligence_report.analyze_skill_gaps")
@patch("resume_processor.career_intelligence_report.recommend_career")
@patch("resume_processor.career_intelligence_report.extract_skills")
@patch("resume_processor.career_intelligence_report.extract_text_from_pdf")
def test_report_with_empty_skills(
    mock_extract_text,
    mock_extract_skills,
    mock_recommend,
    mock_skill_gaps
):
    mock_extract_text.return_value = ""
    mock_extract_skills.return_value = []

    mock_recommend.return_value = {
        "recommendations": [],
        "best_match": None
    }

    mock_skill_gaps.return_value = {
        "total_missing_skills": 0
    }

    result = generate_career_intelligence_report("sample.pdf")

    assert result["candidate_skills"] == []
    assert result["best_match"] is None
    assert result["skill_gap_analysis"]["total_missing_skills"] == 0


@patch("resume_processor.career_intelligence_report.analyze_skill_gaps")
@patch("resume_processor.career_intelligence_report.recommend_career")
@patch("resume_processor.career_intelligence_report.extract_skills")
@patch("resume_processor.career_intelligence_report.extract_text_from_pdf")
def test_skill_gap_analysis_uses_best_match_missing_skills(
    mock_extract_text,
    mock_extract_skills,
    mock_recommend,
    mock_skill_gaps
):
    mock_extract_text.return_value = "Python"
    mock_extract_skills.return_value = ["Python"]

    best_match = {
        "job_role": "ML Engineer",
        "missing_skills": ["TensorFlow", "PyTorch"]
    }

    mock_recommend.return_value = {
        "recommendations": [best_match],
        "best_match": best_match
    }

    mock_skill_gaps.return_value = {"total_missing_skills": 2}

    generate_career_intelligence_report("sample.pdf")

    mock_skill_gaps.assert_called_once_with(
        ["TensorFlow", "PyTorch"]
    )


@patch("resume_processor.career_intelligence_report.analyze_skill_gaps")
@patch("resume_processor.career_intelligence_report.recommend_career")
@patch("resume_processor.career_intelligence_report.extract_skills")
@patch("resume_processor.career_intelligence_report.extract_text_from_pdf")
def test_report_contains_all_required_keys(
    mock_extract_text,
    mock_extract_skills,
    mock_recommend,
    mock_skill_gaps
):
    mock_extract_text.return_value = "Java"
    mock_extract_skills.return_value = ["Java"]

    mock_recommend.return_value = {
        "recommendations": [],
        "best_match": None
    }

    mock_skill_gaps.return_value = {}

    result = generate_career_intelligence_report("sample.pdf")

    assert set(result.keys()) == {
        "candidate_skills",
        "career_recommendations",
        "best_match",
        "skill_gap_analysis"
    }
