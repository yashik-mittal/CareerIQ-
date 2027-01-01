
from resume_processor import career_recommender


def setup_mocks(monkeypatch, scores=None, roles=None, descriptions=None):
    scores = scores if scores is not None else {}

    roles = (
        roles
        if roles is not None
        else ["Data Analyst", "Java Developer"]
    )

    descriptions = (
        descriptions
        if descriptions is not None
        else {
            role: f"{role} job description"
            for role in roles
        }
    )

    monkeypatch.setattr(
        career_recommender,
        "get_available_roles",
        lambda: roles
    )

    monkeypatch.setattr(
        career_recommender,
        "get_job_description",
        lambda role: descriptions.get(role)
    )

    monkeypatch.setattr(
        career_recommender,
        "extract_skills",
        lambda description: ["Python", "SQL"]
    )

    def fake_match(resume_text, resume_skills, job_description, job_skills):
        role = job_description.replace(" job description", "")
        score = scores.get(role, 50)

        return {
            "final_score": score,
            "skill_score": max(0, score - 5),
            "semantic_score": score,
            "context_score": min(100, score + 5),
            "matched_skills": ["Python"],
            "missing_skills": ["SQL"],
            "skill_details": {"Python": "Matched"}
        }

    monkeypatch.setattr(
        career_recommender,
        "calculate_advanced_hybrid_match",
        fake_match
    )


def test_recommendations_include_all_roles(monkeypatch):
    setup_mocks(monkeypatch)

    result = career_recommender.recommend_career("Resume", ["Python"])

    assert len(result["recommendations"]) == 2


def test_recommendations_are_sorted_by_score(monkeypatch):
    setup_mocks(
        monkeypatch,
        scores={"Data Analyst": 65, "Java Developer": 90}
    )

    result = career_recommender.recommend_career("Resume", ["Python"])

    scores = [item["final_score"] for item in result["recommendations"]]

    assert scores == sorted(scores, reverse=True)


def test_best_match_is_highest_scoring_role(monkeypatch):
    setup_mocks(
        monkeypatch,
        scores={"Data Analyst": 65, "Java Developer": 90}
    )

    result = career_recommender.recommend_career("Resume", ["Python"])

    assert result["best_match"]["job_role"] == "Java Developer"
    assert result["best_match"]["final_score"] == 90


def test_strong_match_category(monkeypatch):
    setup_mocks(monkeypatch, roles=["Data Analyst"],
                scores={"Data Analyst": 85})

    result = career_recommender.recommend_career("Resume", ["Python"])

    assert result["recommendations"][0]["category"] == "Strong Match"


def test_moderate_match_category(monkeypatch):
    setup_mocks(monkeypatch, roles=["Data Analyst"],
                scores={"Data Analyst": 65})

    result = career_recommender.recommend_career("Resume", ["Python"])

    assert result["recommendations"][0]["category"] == "Moderate Match"


def test_low_match_category(monkeypatch):
    setup_mocks(monkeypatch, roles=["Data Analyst"],
                scores={"Data Analyst": 45})

    result = career_recommender.recommend_career("Resume", ["Python"])

    assert result["recommendations"][0]["category"] == "Low Match"


def test_very_low_match_category(monkeypatch):
    setup_mocks(monkeypatch, roles=["Data Analyst"],
                scores={"Data Analyst": 25})

    result = career_recommender.recommend_career("Resume", ["Python"])

    assert result["recommendations"][0]["category"] == "Very Low Match"


def test_missing_job_description_is_skipped(monkeypatch):
    setup_mocks(
        monkeypatch,
        roles=["Data Analyst", "Java Developer"],
        descriptions={
            "Data Analyst": "Data Analyst job description",
            "Java Developer": None
        }
    )

    result = career_recommender.recommend_career("Resume", ["Python"])

    assert len(result["recommendations"]) == 1
    assert result["recommendations"][0]["job_role"] == "Data Analyst"


def test_empty_roles_return_no_best_match(monkeypatch):
    setup_mocks(monkeypatch, roles=[], descriptions={})

    result = career_recommender.recommend_career("Resume", ["Python"])

    assert result["recommendations"] == []
    assert result["best_match"] is None


def test_recommendation_contains_required_fields(monkeypatch):
    setup_mocks(monkeypatch)

    result = career_recommender.recommend_career("Resume", ["Python"])

    required_fields = {
        "job_role",
        "final_score",
        "skill_score",
        "semantic_score",
        "context_score",
        "category",
        "matched_skills",
        "missing_skills",
        "skill_details"
    }

    assert required_fields.issubset(
        result["recommendations"][0].keys()
    )
