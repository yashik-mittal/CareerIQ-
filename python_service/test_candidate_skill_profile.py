
import resume_processor.candidate_skill_profile as profile_module


def mock_pipeline(monkeypatch):
    monkeypatch.setattr(
        profile_module,
        "extract_text_from_pdf",
        lambda path: "Raw resume text"
    )

    monkeypatch.setattr(
        profile_module,
        "clean_resume_text",
        lambda text: "Cleaned resume text"
    )

    monkeypatch.setattr(
        profile_module,
        "extract_skills",
        lambda text: ["Python", "SQL"]
    )

    monkeypatch.setattr(
        profile_module,
        "categorize_skills",
        lambda skills: {
            "Programming Languages": ["Python"],
            "Databases": ["SQL"]
        }
    )

    monkeypatch.setattr(
        profile_module,
        "generate_skill_statistics",
        lambda categories: {
            "total_skills": 2,
            "category_counts": {
                "Programming Languages": 1,
                "Databases": 1
            },
            "category_percentages": {
                "Programming Languages": 50,
                "Databases": 50
            },
            "strongest_category": "Programming Languages"
        }
    )


def test_profile_output_structure(monkeypatch):
    mock_pipeline(monkeypatch)

    result = profile_module.generate_candidate_skill_profile(
        "resume.pdf"
    )

    assert "cleaned_text" in result
    assert "extracted_skills" in result
    assert "categorized_skills" in result
    assert "statistics" in result


def test_resume_path_passed_to_extractor(monkeypatch):
    captured = {}

    def fake_extract(path):
        captured["path"] = path
        return "Resume text"

    monkeypatch.setattr(
        profile_module,
        "extract_text_from_pdf",
        fake_extract
    )
    monkeypatch.setattr(
        profile_module,
        "clean_resume_text",
        lambda text: text
    )
    monkeypatch.setattr(
        profile_module,
        "extract_skills",
        lambda text: []
    )
    monkeypatch.setattr(
        profile_module,
        "categorize_skills",
        lambda skills: {}
    )
    monkeypatch.setattr(
        profile_module,
        "generate_skill_statistics",
        lambda categories: {}
    )

    profile_module.generate_candidate_skill_profile("sample.pdf")

    assert captured["path"] == "sample.pdf"


def test_cleaned_resume_text(monkeypatch):
    mock_pipeline(monkeypatch)

    result = profile_module.generate_candidate_skill_profile(
        "resume.pdf"
    )

    assert result["cleaned_text"] == "Cleaned resume text"


def test_extracted_skills(monkeypatch):
    mock_pipeline(monkeypatch)

    result = profile_module.generate_candidate_skill_profile(
        "resume.pdf"
    )

    assert result["extracted_skills"] == ["Python", "SQL"]


def test_categorized_skills(monkeypatch):
    mock_pipeline(monkeypatch)

    result = profile_module.generate_candidate_skill_profile(
        "resume.pdf"
    )

    assert result["categorized_skills"] == {
        "Programming Languages": ["Python"],
        "Databases": ["SQL"]
    }


def test_skill_statistics(monkeypatch):
    mock_pipeline(monkeypatch)

    result = profile_module.generate_candidate_skill_profile(
        "resume.pdf"
    )

    assert result["statistics"]["total_skills"] == 2
    assert result["statistics"]["strongest_category"] == (
        "Programming Languages"
    )


def test_empty_resume(monkeypatch):
    monkeypatch.setattr(
        profile_module,
        "extract_text_from_pdf",
        lambda path: ""
    )
    monkeypatch.setattr(
        profile_module,
        "clean_resume_text",
        lambda text: ""
    )
    monkeypatch.setattr(
        profile_module,
        "extract_skills",
        lambda text: []
    )
    monkeypatch.setattr(
        profile_module,
        "categorize_skills",
        lambda skills: {}
    )
    monkeypatch.setattr(
        profile_module,
        "generate_skill_statistics",
        lambda categories: {
            "total_skills": 0,
            "category_counts": {},
            "category_percentages": {},
            "strongest_category": None
        }
    )

    result = profile_module.generate_candidate_skill_profile(
        "empty.pdf"
    )

    assert result["cleaned_text"] == ""
    assert result["extracted_skills"] == []
    assert result["categorized_skills"] == {}
    assert result["statistics"]["total_skills"] == 0


def test_pipeline_receives_cleaned_text(monkeypatch):
    captured = {}

    mock_pipeline(monkeypatch)

    def fake_extract_skills(text):
        captured["text"] = text
        return ["Python"]

    monkeypatch.setattr(
        profile_module,
        "extract_skills",
        fake_extract_skills
    )

    profile_module.generate_candidate_skill_profile("resume.pdf")

    assert captured["text"] == "Cleaned resume text"


def test_categorizer_receives_extracted_skills(monkeypatch):
    captured = {}

    mock_pipeline(monkeypatch)

    def fake_categorize(skills):
        captured["skills"] = skills
        return {"Programming Languages": skills}

    monkeypatch.setattr(
        profile_module,
        "categorize_skills",
        fake_categorize
    )

    profile_module.generate_candidate_skill_profile("resume.pdf")

    assert captured["skills"] == ["Python", "SQL"]


def test_statistics_receives_categorized_skills(monkeypatch):
    captured = {}

    mock_pipeline(monkeypatch)

    def fake_statistics(categories):
        captured["categories"] = categories
        return {"total_skills": 2}

    monkeypatch.setattr(
        profile_module,
        "generate_skill_statistics",
        fake_statistics
    )

    profile_module.generate_candidate_skill_profile("resume.pdf")

    assert captured["categories"] == {
        "Programming Languages": ["Python"],
        "Databases": ["SQL"]
    }
