
from resume_processor import hybrid_matcher


def setup_mocks(monkeypatch):
    monkeypatch.setattr(
        hybrid_matcher,
        "match_resume_with_job",
        lambda resume_skills, job_skills: {
            "match_percentage": 80,
            "matched_skills": ["Python", "SQL"],
            "missing_skills": ["Power BI"]
        }
    )

    monkeypatch.setattr(
        hybrid_matcher,
        "calculate_semantic_similarity",
        lambda resume_text, job_description: 70
    )


def test_returns_all_required_fields(monkeypatch):
    setup_mocks(monkeypatch)

    result = hybrid_matcher.calculate_hybrid_match(
        "Resume", ["Python"], "Job", ["Python", "SQL"]
    )

    assert {
        "skill_score",
        "semantic_score",
        "final_score",
        "category",
        "matched_skills",
        "missing_skills"
    }.issubset(result.keys())


def test_skill_score(monkeypatch):
    setup_mocks(monkeypatch)

    result = hybrid_matcher.calculate_hybrid_match(
        "Resume", ["Python"], "Job", ["Python"]
    )

    assert result["skill_score"] == 80


def test_semantic_score(monkeypatch):
    setup_mocks(monkeypatch)

    result = hybrid_matcher.calculate_hybrid_match(
        "Resume", ["Python"], "Job", ["Python"]
    )

    assert result["semantic_score"] == 70


def test_weighted_final_score(monkeypatch):
    setup_mocks(monkeypatch)

    result = hybrid_matcher.calculate_hybrid_match(
        "Resume", ["Python"], "Job", ["Python"]
    )

    assert result["final_score"] == 77


def test_strong_match_category(monkeypatch):
    setup_mocks(monkeypatch)

    monkeypatch.setattr(
        hybrid_matcher,
        "match_resume_with_job",
        lambda r, j: {
            "match_percentage": 100,
            "matched_skills": ["Python"],
            "missing_skills": []
        }
    )

    monkeypatch.setattr(
        hybrid_matcher,
        "calculate_semantic_similarity",
        lambda r, j: 100
    )

    result = hybrid_matcher.calculate_hybrid_match(
        "Resume", ["Python"], "Job", ["Python"]
    )

    assert result["category"] == "Strong Match"


def test_moderate_match_category(monkeypatch):
    setup_mocks(monkeypatch)

    result = hybrid_matcher.calculate_hybrid_match(
        "Resume", ["Python"], "Job", ["Python"]
    )

    assert result["category"] == "Moderate Match"


def test_low_match_category(monkeypatch):
    monkeypatch.setattr(
        hybrid_matcher,
        "match_resume_with_job",
        lambda r, j: {
            "match_percentage": 50,
            "matched_skills": ["Python"],
            "missing_skills": ["SQL"]
        }
    )

    monkeypatch.setattr(
        hybrid_matcher,
        "calculate_semantic_similarity",
        lambda r, j: 30
    )

    result = hybrid_matcher.calculate_hybrid_match(
        "Resume", ["Python"], "Job", ["Python", "SQL"]
    )

    assert result["category"] == "Low Match"


def test_very_low_match_category(monkeypatch):
    monkeypatch.setattr(
        hybrid_matcher,
        "match_resume_with_job",
        lambda r, j: {
            "match_percentage": 0,
            "matched_skills": [],
            "missing_skills": ["Python"]
        }
    )

    monkeypatch.setattr(
        hybrid_matcher,
        "calculate_semantic_similarity",
        lambda r, j: 0
    )

    result = hybrid_matcher.calculate_hybrid_match(
        "Resume", [], "Job", ["Python"]
    )

    assert result["category"] == "Very Low Match"


def test_matched_and_missing_skills(monkeypatch):
    setup_mocks(monkeypatch)

    result = hybrid_matcher.calculate_hybrid_match(
        "Resume", ["Python", "SQL"], "Job", ["Python", "SQL", "Power BI"]
    )

    assert result["matched_skills"] == ["Python", "SQL"]
    assert result["missing_skills"] == ["Power BI"]
