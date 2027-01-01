
from resume_processor import advanced_career_intelligence as career


def test_generate_report_with_best_match(monkeypatch):

    resume_analysis = {
        "resume_text": "Python SQL Machine Learning",
        "all_skills": ["Python", "SQL"],
        "statistics": {"total": 2},
        "skill_context": {"technical": ["Python", "SQL"]},
        "skill_strength": {"overall_strength": 75}
    }

    career_result = {
        "recommendations": [{"job_role": "Data Analyst"}],
        "best_match": {
            "job_role": "Data Analyst",
            "missing_skills": ["Excel"]
        }
    }

    gap_result = {
        "total_missing_skills": 1,
        "high_priority": [{"skill": "Excel"}],
        "medium_priority": [],
        "low_priority": [],
        "learning_plan": []
    }

    monkeypatch.setattr(
        career,
        "analyze_resume",
        lambda path: resume_analysis
    )

    monkeypatch.setattr(
        career,
        "recommend_career",
        lambda text, skills: career_result
    )

    monkeypatch.setattr(
        career,
        "analyze_skill_gaps",
        lambda skills: gap_result
    )

    report = career.generate_advanced_career_intelligence(
        "sample.pdf"
    )

    assert report["candidate_skills"] == ["Python", "SQL"]
    assert report["total_skills"] == 2
    assert report["career_recommendations"] == career_result["recommendations"]
    assert report["best_match"] == career_result["best_match"]
    assert report["skill_gap_analysis"] == gap_result


def test_generate_report_without_best_match(monkeypatch):

    resume_analysis = {
        "resume_text": "Python",
        "all_skills": ["Python"],
        "statistics": {},
        "skill_context": {},
        "skill_strength": {}
    }

    career_result = {
        "recommendations": [],
        "best_match": None
    }

    gap_result = {
        "total_missing_skills": 0,
        "high_priority": [],
        "medium_priority": [],
        "low_priority": [],
        "learning_plan": []
    }

    monkeypatch.setattr(
        career,
        "analyze_resume",
        lambda path: resume_analysis
    )

    monkeypatch.setattr(
        career,
        "recommend_career",
        lambda text, skills: career_result
    )

    captured_skills = []

    def mock_skill_gaps(skills):
        captured_skills.append(skills)
        return gap_result

    monkeypatch.setattr(
        career,
        "analyze_skill_gaps",
        mock_skill_gaps
    )

    report = career.generate_advanced_career_intelligence(
        "sample.pdf"
    )

    assert report["best_match"] is None
    assert report["career_recommendations"] == []
    assert captured_skills == [[]]
    assert report["skill_gap_analysis"] == gap_result


def test_resume_path_is_passed_to_analyzer(monkeypatch):

    captured = []

    monkeypatch.setattr(
        career,
        "analyze_resume",
        lambda path: captured.append(path) or {
            "resume_text": "",
            "all_skills": [],
            "statistics": {},
            "skill_context": {},
            "skill_strength": {}
        }
    )

    monkeypatch.setattr(
        career,
        "recommend_career",
        lambda text, skills: {
            "recommendations": [],
            "best_match": None
        }
    )

    monkeypatch.setattr(
        career,
        "analyze_skill_gaps",
        lambda skills: {}
    )

    career.generate_advanced_career_intelligence(
        "my_resume.pdf"
    )

    assert captured == ["my_resume.pdf"]
