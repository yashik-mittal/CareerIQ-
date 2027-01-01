
import resume_processor.skill_gap_analyzer as skill_gap_analyzer


def test_empty_missing_skills():
    result = skill_gap_analyzer.analyze_skill_gaps([])

    assert result["total_missing_skills"] == 0
    assert result["high_priority"] == []
    assert result["medium_priority"] == []
    assert result["low_priority"] == []
    assert result["learning_plan"] == []


def test_total_missing_skills_count():
    result = skill_gap_analyzer.analyze_skill_gaps(
        ["Excel", "Power BI", "SQL"]
    )

    assert result["total_missing_skills"] == 3


def test_learning_plan_generated():
    result = skill_gap_analyzer.analyze_skill_gaps(["Excel"])

    assert len(result["learning_plan"]) == 1
    assert result["learning_plan"][0]["skill"] == "Excel"


def test_high_priority_group(monkeypatch):
    monkeypatch.setattr(
        skill_gap_analyzer,
        "recommend_learning",
        lambda skills: [
            {"skill": "Excel", "priority": "High"}
        ]
    )

    result = skill_gap_analyzer.analyze_skill_gaps(["Excel"])

    assert len(result["high_priority"]) == 1
    assert result["high_priority"][0]["skill"] == "Excel"


def test_medium_priority_group(monkeypatch):
    monkeypatch.setattr(
        skill_gap_analyzer,
        "recommend_learning",
        lambda skills: [
            {"skill": "Docker", "priority": "Medium"}
        ]
    )

    result = skill_gap_analyzer.analyze_skill_gaps(["Docker"])

    assert len(result["medium_priority"]) == 1
    assert result["medium_priority"][0]["skill"] == "Docker"


def test_low_priority_group(monkeypatch):
    monkeypatch.setattr(
        skill_gap_analyzer,
        "recommend_learning",
        lambda skills: [
            {"skill": "HTML", "priority": "Low"}
        ]
    )

    result = skill_gap_analyzer.analyze_skill_gaps(["HTML"])

    assert len(result["low_priority"]) == 1
    assert result["low_priority"][0]["skill"] == "HTML"


def test_multiple_priority_groups(monkeypatch):
    monkeypatch.setattr(
        skill_gap_analyzer,
        "recommend_learning",
        lambda skills: [
            {"skill": "Excel", "priority": "High"},
            {"skill": "Docker", "priority": "Medium"},
            {"skill": "HTML", "priority": "Low"}
        ]
    )

    result = skill_gap_analyzer.analyze_skill_gaps(
        ["Excel", "Docker", "HTML"]
    )

    assert len(result["high_priority"]) == 1
    assert len(result["medium_priority"]) == 1
    assert len(result["low_priority"]) == 1
    assert result["total_missing_skills"] == 3


def test_learning_plan_contains_all_recommendations(monkeypatch):
    recommendations = [
        {"skill": "Excel", "priority": "High"},
        {"skill": "Docker", "priority": "Medium"}
    ]

    monkeypatch.setattr(
        skill_gap_analyzer,
        "recommend_learning",
        lambda skills: recommendations
    )

    result = skill_gap_analyzer.analyze_skill_gaps(
        ["Excel", "Docker"]
    )

    assert result["learning_plan"] == recommendations
