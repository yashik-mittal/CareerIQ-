
import resume_processor.resume_skill_analyzer as analyzer


def test_output_structure():
    result = analyzer.analyze_resume_skills({})

    assert "skills" in result
    assert "categorized_skills" in result
    assert "total_skills" in result
    assert "section_found" in result


def test_missing_technical_section():
    result = analyzer.analyze_resume_skills({})

    assert result["skills"] == []
    assert result["categorized_skills"] == {}
    assert result["total_skills"] == 0
    assert result["section_found"] is False


def test_empty_technical_section():
    result = analyzer.analyze_resume_skills({
        "Technical Skills": ""
    })

    assert result["section_found"] is False
    assert result["total_skills"] == 0


def test_whitespace_technical_section():
    result = analyzer.analyze_resume_skills({
        "Technical Skills": "   "
    })

    assert result["section_found"] is False
    assert result["skills"] == []


def test_extract_skills(monkeypatch):
    monkeypatch.setattr(
        analyzer,
        "extract_skills",
        lambda text: ["Python", "Java", "SQL"]
    )

    result = analyzer.analyze_resume_skills({
        "Technical Skills": "Python Java SQL"
    })

    assert result["skills"] == ["Python", "Java", "SQL"]


def test_categorize_extracted_skills(monkeypatch):
    monkeypatch.setattr(
        analyzer,
        "extract_skills",
        lambda text: ["Python", "SQL"]
    )

    monkeypatch.setattr(
        analyzer,
        "categorize_skills",
        lambda skills: {
            "Programming Languages": ["Python"],
            "Databases": ["SQL"]
        }
    )

    result = analyzer.analyze_resume_skills({
        "Technical Skills": "Python SQL"
    })

    assert result["categorized_skills"] == {
        "Programming Languages": ["Python"],
        "Databases": ["SQL"]
    }


def test_total_skills_count(monkeypatch):
    monkeypatch.setattr(
        analyzer,
        "extract_skills",
        lambda text: ["Python", "Java", "SQL"]
    )

    result = analyzer.analyze_resume_skills({
        "Technical Skills": "Python Java SQL"
    })

    assert result["total_skills"] == 3


def test_section_found_true(monkeypatch):
    monkeypatch.setattr(
        analyzer,
        "extract_skills",
        lambda text: ["Python"]
    )

    result = analyzer.analyze_resume_skills({
        "Technical Skills": "Python"
    })

    assert result["section_found"] is True


def test_other_sections_are_ignored(monkeypatch):
    monkeypatch.setattr(
        analyzer,
        "extract_skills",
        lambda text: ["Java"] if text == "Java" else []
    )

    result = analyzer.analyze_resume_skills({
        "Projects": "Python",
        "Work Experience": "SQL",
        "Technical Skills": "Java"
    })

    assert result["skills"] == ["Java"]
    assert result["total_skills"] == 1


def test_categorization_receives_extracted_skills(monkeypatch):
    captured = {}

    monkeypatch.setattr(
        analyzer,
        "extract_skills",
        lambda text: ["Python", "SQL"]
    )

    def fake_categorize(skills):
        captured["skills"] = skills
        return {"Other Skills": skills}

    monkeypatch.setattr(
        analyzer,
        "categorize_skills",
        fake_categorize
    )

    analyzer.analyze_resume_skills({
        "Technical Skills": "Python SQL"
    })

    assert captured["skills"] == ["Python", "SQL"]
