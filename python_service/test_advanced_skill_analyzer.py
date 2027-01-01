
import resume_processor.advanced_skill_analyzer as analyzer


def test_output_structure():
    result = analyzer.analyze_skills_by_section({})

    assert "section_wise_skills" in result
    assert "all_skills" in result
    assert "total_unique_skills" in result


def test_target_sections_present():
    result = analyzer.analyze_skills_by_section({})

    expected = [
        "Technical Skills",
        "Projects",
        "Work Experience"
    ]

    assert list(result["section_wise_skills"].keys()) == expected


def test_extract_skills_from_technical_section(monkeypatch):
    monkeypatch.setattr(
        analyzer,
        "extract_skills",
        lambda text: ["Python", "SQL"] if text else []
    )

    result = analyzer.analyze_skills_by_section({
        "Technical Skills": "Python and SQL"
    })

    assert result["section_wise_skills"]["Technical Skills"] == [
        "Python", "SQL"
    ]


def test_extract_skills_from_projects(monkeypatch):
    monkeypatch.setattr(
        analyzer,
        "extract_skills",
        lambda text: ["Java"] if text else []
    )

    result = analyzer.analyze_skills_by_section({
        "Projects": "Built a Java application"
    })

    assert result["section_wise_skills"]["Projects"] == ["Java"]


def test_extract_skills_from_work_experience(monkeypatch):
    monkeypatch.setattr(
        analyzer,
        "extract_skills",
        lambda text: ["Python"] if text else []
    )

    result = analyzer.analyze_skills_by_section({
        "Work Experience": "Python developer"
    })

    assert result["section_wise_skills"]["Work Experience"] == [
        "Python"
    ]


def test_unique_skills_across_sections(monkeypatch):
    monkeypatch.setattr(
        analyzer,
        "extract_skills",
        lambda text: ["Python", "SQL"] if text else []
    )

    result = analyzer.analyze_skills_by_section({
        "Technical Skills": "Python SQL",
        "Projects": "Python SQL",
        "Work Experience": "Python SQL"
    })

    assert result["all_skills"] == ["Python", "SQL"]
    assert result["total_unique_skills"] == 2


def test_skills_sorted_alphabetically(monkeypatch):
    monkeypatch.setattr(
        analyzer,
        "extract_skills",
        lambda text: ["Python", "Java", "Excel"] if text else []
    )

    result = analyzer.analyze_skills_by_section({
        "Technical Skills": "Some skills"
    })

    assert result["all_skills"] == ["Excel", "Java", "Python"]


def test_empty_sections():
    result = analyzer.analyze_skills_by_section({})

    assert result["all_skills"] == []
    assert result["total_unique_skills"] == 0


def test_missing_target_sections(monkeypatch):
    monkeypatch.setattr(
        analyzer,
        "extract_skills",
        lambda text: ["Python"] if text else []
    )

    result = analyzer.analyze_skills_by_section({
        "Education": "Computer Science"
    })

    assert result["all_skills"] == []
    assert result["total_unique_skills"] == 0
