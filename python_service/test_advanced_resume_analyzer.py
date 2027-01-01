
from resume_processor import advanced_resume_analyzer as analyzer


def setup_mock_pipeline(monkeypatch):

    monkeypatch.setattr(
        analyzer,
        "extract_text_from_pdf",
        lambda path: "Rahul Sharma Python SQL"
    )

    monkeypatch.setattr(
        analyzer,
        "clean_resume_text",
        lambda text: text.strip()
    )

    monkeypatch.setattr(
        analyzer,
        "detect_resume_sections",
        lambda text: {"skills": text}
    )

    monkeypatch.setattr(
        analyzer,
        "analyze_skills_by_section",
        lambda sections: {
            "section_wise_skills": {
                "skills": ["Python", "SQL"]
            },
            "all_skills": ["Python", "SQL"]
        }
    )

    monkeypatch.setattr(
        analyzer,
        "categorize_skills",
        lambda skills: {
            "Programming": ["Python"],
            "Database": ["SQL"]
        }
    )

    monkeypatch.setattr(
        analyzer,
        "generate_skill_statistics",
        lambda categories: {"total_skills": 2}
    )

    monkeypatch.setattr(
        analyzer,
        "analyze_skill_context",
        lambda text, skills: {
            "Python": "strong",
            "SQL": "developing"
        }
    )

    monkeypatch.setattr(
        analyzer,
        "calculate_candidate_skill_strength",
        lambda context: {"overall_strength": 80}
    )


def test_analyze_resume_output_structure(monkeypatch):
    setup_mock_pipeline(monkeypatch)

    result = analyzer.analyze_resume("sample_resume.pdf")

    required_fields = {
        "resume_text",
        "detected_sections",
        "section_wise_skills",
        "all_skills",
        "categorized_skills",
        "statistics",
        "skill_context",
        "skill_strength"
    }

    assert required_fields.issubset(result.keys())


def test_analyze_resume_extracts_skills(monkeypatch):
    setup_mock_pipeline(monkeypatch)

    result = analyzer.analyze_resume("sample_resume.pdf")

    assert result["all_skills"] == ["Python", "SQL"]


def test_analyze_resume_categorizes_skills(monkeypatch):
    setup_mock_pipeline(monkeypatch)

    result = analyzer.analyze_resume("sample_resume.pdf")

    assert result["categorized_skills"]["Programming"] == ["Python"]
    assert result["categorized_skills"]["Database"] == ["SQL"]


def test_analyze_resume_generates_statistics(monkeypatch):
    setup_mock_pipeline(monkeypatch)

    result = analyzer.analyze_resume("sample_resume.pdf")

    assert result["statistics"]["total_skills"] == 2


def test_analyze_resume_calculates_skill_strength(monkeypatch):
    setup_mock_pipeline(monkeypatch)

    result = analyzer.analyze_resume("sample_resume.pdf")

    assert result["skill_strength"]["overall_strength"] == 80
