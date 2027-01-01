
from resume_processor.learning_recommender import (
    recommend_learning,
    LEARNING_RESOURCES
)


def test_known_skill_recommendation():
    results = recommend_learning(["Excel"])

    assert len(results) == 1
    assert results[0]["skill"] == "Excel"
    assert results[0]["priority"] == "High"
    assert results[0]["duration"] == "2-3 weeks"


def test_unknown_skill_recommendation():
    results = recommend_learning(["Docker"])

    assert len(results) == 1
    assert results[0]["skill"] == "Docker"
    assert results[0]["priority"] == "Medium"
    assert results[0]["duration"] == "1-2 weeks"


def test_multiple_skill_recommendations():
    skills = ["Excel", "Java", "Machine Learning"]

    results = recommend_learning(skills)

    assert len(results) == 3

    recommended_skills = [
        item["skill"] for item in results
    ]

    assert recommended_skills == skills


def test_empty_skill_list():
    results = recommend_learning([])

    assert results == []


def test_skill_name_case_insensitive():
    results = recommend_learning(["PYTHON"])

    assert results[0]["priority"] == "High"
    assert results[0]["skill"] == "PYTHON"


def test_recommendation_structure():
    results = recommend_learning(["SQL"])

    required_fields = {
        "skill",
        "priority",
        "topics",
        "duration"
    }

    assert required_fields.issubset(results[0].keys())


def test_all_learning_resources_have_required_fields():
    for skill, details in LEARNING_RESOURCES.items():

        assert "priority" in details
        assert "topics" in details
        assert "duration" in details

        assert details["priority"] in ["High", "Medium", "Low"]
        assert details["topics"]
        assert details["duration"]
