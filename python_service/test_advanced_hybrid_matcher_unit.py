
from resume_processor import advanced_hybrid_matcher


def setup_mocks(monkeypatch):
    monkeypatch.setattr(
        advanced_hybrid_matcher,
        "match_resume_with_job",
        lambda resume_skills, job_skills: {
            "match_percentage": 80,
            "matched_skills": ["Python", "SQL"],
            "missing_skills": ["Power BI"]
        }
    )

    monkeypatch.setattr(
        advanced_hybrid_matcher,
        "calculate_semantic_similarity",
        lambda resume_text, job_description: 70
    )

    monkeypatch.setattr(
        advanced_hybrid_matcher,
        "calculate_context_aware_match",
        lambda resume_text, job_description: {
            "context_match_score": 60,
            "skill_details": {
                "Python": "Matched",
                "SQL": "Matched"
            }
        }
    )


def test_returns_all_required_fields(monkeypatch):
    setup_mocks(monkeypatch)

    result = advanced_hybrid_matcher.calculate_advanced_hybrid_match(
        "Python SQL resume",
        ["Python", "SQL"],
        "Python SQL Power BI job",
        ["Python", "SQL", "Power BI"]
    )

    required_fields = {
        "skill_score",
        "semantic_score",
        "context_score",
        "final_score",
        "matched_skills",
        "missing_skills",
        "skill_details"
    }

    assert required_fields.issubset(result.keys())


def test_skill_score_is_correct(monkeypatch):
    setup_mocks(monkeypatch)

    result = advanced_hybrid_matcher.calculate_advanced_hybrid_match(
        "Resume", ["Python"], "Job", ["Python"]
    )

    assert result["skill_score"] == 80


def test_semantic_score_is_correct(monkeypatch):
    setup_mocks(monkeypatch)

    result = advanced_hybrid_matcher.calculate_advanced_hybrid_match(
        "Resume", ["Python"], "Job", ["Python"]
    )

    assert result["semantic_score"] == 70


def test_context_score_is_correct(monkeypatch):
    setup_mocks(monkeypatch)

    result = advanced_hybrid_matcher.calculate_advanced_hybrid_match(
        "Resume", ["Python"], "Job", ["Python"]
    )

    assert result["context_score"] == 60


def test_hybrid_score_uses_correct_weights(monkeypatch):
    setup_mocks(monkeypatch)

    result = advanced_hybrid_matcher.calculate_advanced_hybrid_match(
        "Resume", ["Python"], "Job", ["Python"]
    )

    # 80*0.50 + 70*0.20 + 60*0.30 = 71
    assert result["final_score"] == 72.00


def test_hybrid_score_is_rounded_to_two_decimals(monkeypatch):
    monkeypatch.setattr(
        advanced_hybrid_matcher,
        "match_resume_with_job",
        lambda resume_skills, job_skills: {
            "match_percentage": 83.33,
            "matched_skills": ["Python"],
            "missing_skills": ["SQL"]
        }
    )

    monkeypatch.setattr(
        advanced_hybrid_matcher,
        "calculate_semantic_similarity",
        lambda resume_text, job_description: 66.67
    )

    monkeypatch.setattr(
        advanced_hybrid_matcher,
        "calculate_context_aware_match",
        lambda resume_text, job_description: {
            "context_match_score": 77.77,
            "skill_details": {"Python": "Matched"}
        }
    )

    result = advanced_hybrid_matcher.calculate_advanced_hybrid_match(
        "Resume", ["Python"], "Job", ["Python", "SQL"]
    )

    expected = round(
        83.33 * 0.50 + 66.67 * 0.20 + 77.77 * 0.30,
        2
    )

    assert result["final_score"] == expected


def test_matched_skills_are_returned(monkeypatch):
    setup_mocks(monkeypatch)

    result = advanced_hybrid_matcher.calculate_advanced_hybrid_match(
        "Resume", ["Python", "SQL"], "Job", ["Python", "SQL"]
    )

    assert result["matched_skills"] == ["Python", "SQL"]


def test_missing_skills_are_returned(monkeypatch):
    setup_mocks(monkeypatch)

    result = advanced_hybrid_matcher.calculate_advanced_hybrid_match(
        "Resume", ["Python", "SQL"], "Job", ["Python", "SQL", "Power BI"]
    )

    assert result["missing_skills"] == ["Power BI"]


def test_skill_details_are_returned(monkeypatch):
    setup_mocks(monkeypatch)

    result = advanced_hybrid_matcher.calculate_advanced_hybrid_match(
        "Resume", ["Python"], "Job", ["Python"]
    )

    assert result["skill_details"] == {
        "Python": "Matched",
        "SQL": "Matched"
    }


def test_all_matching_scores_are_zero(monkeypatch):
    monkeypatch.setattr(
        advanced_hybrid_matcher,
        "match_resume_with_job",
        lambda resume_skills, job_skills: {
            "match_percentage": 0,
            "matched_skills": [],
            "missing_skills": ["Python"]
        }
    )

    monkeypatch.setattr(
        advanced_hybrid_matcher,
        "calculate_semantic_similarity",
        lambda resume_text, job_description: 0
    )

    monkeypatch.setattr(
        advanced_hybrid_matcher,
        "calculate_context_aware_match",
        lambda resume_text, job_description: {
            "context_match_score": 0,
            "skill_details": {}
        }
    )

    result = advanced_hybrid_matcher.calculate_advanced_hybrid_match(
        "Resume", [], "Job", ["Python"]
    )

    assert result["final_score"] == 0
