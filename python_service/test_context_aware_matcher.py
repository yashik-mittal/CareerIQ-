
from resume_processor import context_aware_matcher


def setup_mocks(monkeypatch, resume_skills=None, required_skills=None,
                skill_context=None):

    resume_skills = (
        resume_skills if resume_skills is not None else ["Python", "SQL"]
    )

    required_skills = (
        required_skills if required_skills is not None else ["Python", "SQL"]
    )

    skill_context = (
        skill_context if skill_context is not None else [
            {
                "skill": "Python",
                "context": "Practical Usage",
                "evidence": "Used Python in projects"
            },
            {
                "skill": "SQL",
                "context": "Mentioned in Resume",
                "evidence": "Knowledge of SQL"
            }
        ]
    )

    def fake_extract_skills(text):
        if text == "Resume":
            return resume_skills

        return required_skills

    monkeypatch.setattr(
        context_aware_matcher,
        "extract_skills",
        fake_extract_skills
    )

    monkeypatch.setattr(
        context_aware_matcher,
        "analyze_skill_context",
        lambda text, skills: skill_context
    )


def test_returns_required_fields(monkeypatch):
    setup_mocks(monkeypatch)

    result = context_aware_matcher.calculate_context_aware_match(
        "Resume", "Job"
    )

    required_fields = {
        "context_match_score",
        "required_skills",
        "skill_details",
        "matched_skills",
        "missing_skills"
    }

    assert required_fields.issubset(result.keys())


def test_practical_usage_gets_100_score(monkeypatch):
    setup_mocks(
        monkeypatch,
        resume_skills=["Python"],
        required_skills=["Python"],
        skill_context=[{
            "skill": "Python",
            "context": "Practical Usage",
            "evidence": "Built Python projects"
        }]
    )

    result = context_aware_matcher.calculate_context_aware_match(
        "Resume", "Job"
    )

    assert result["context_match_score"] == 100


def test_mentioned_in_resume_gets_60_score(monkeypatch):
    setup_mocks(
        monkeypatch,
        resume_skills=["SQL"],
        required_skills=["SQL"],
        skill_context=[{
            "skill": "SQL",
            "context": "Mentioned in Resume",
            "evidence": "SQL knowledge"
        }]
    )

    result = context_aware_matcher.calculate_context_aware_match(
        "Resume", "Job"
    )

    assert result["context_match_score"] == 60


def test_learning_interest_gets_40_score(monkeypatch):
    setup_mocks(
        monkeypatch,
        resume_skills=["Python"],
        required_skills=["Python"],
        skill_context=[{
            "skill": "Python",
            "context": "Learning Interest",
            "evidence": "Currently learning Python"
        }]
    )

    result = context_aware_matcher.calculate_context_aware_match(
        "Resume", "Job"
    )

    assert result["context_match_score"] == 40


def test_missing_skill_gets_zero_score(monkeypatch):
    setup_mocks(
        monkeypatch,
        resume_skills=[],
        required_skills=["Python"],
        skill_context=[]
    )

    result = context_aware_matcher.calculate_context_aware_match(
        "Resume", "Job"
    )

    assert result["context_match_score"] == 0
    assert result["missing_skills"] == ["Python"]


def test_multiple_skills_average_score(monkeypatch):
    setup_mocks(monkeypatch)

    result = context_aware_matcher.calculate_context_aware_match(
        "Resume", "Job"
    )

    # (100 + 60) / 2 = 80
    assert result["context_match_score"] == 80


def test_empty_required_skills_return_zero(monkeypatch):
    setup_mocks(
        monkeypatch,
        resume_skills=["Python"],
        required_skills=[],
        skill_context=[]
    )

    result = context_aware_matcher.calculate_context_aware_match(
        "Resume", "Job"
    )

    assert result["context_match_score"] == 0
    assert result["required_skills"] == []
    assert result["skill_details"] == []
    assert result["matched_skills"] == []
    assert result["missing_skills"] == []


def test_matched_and_missing_skills_are_separated(monkeypatch):
    setup_mocks(
        monkeypatch,
        resume_skills=["Python"],
        required_skills=["Python", "Java"],
        skill_context=[{
            "skill": "Python",
            "context": "Practical Usage",
            "evidence": "Python project"
        }]
    )

    result = context_aware_matcher.calculate_context_aware_match(
        "Resume", "Job"
    )

    assert result["matched_skills"] == ["Python"]
    assert result["missing_skills"] == ["Java"]


def test_skill_matching_is_case_insensitive(monkeypatch):
    setup_mocks(
        monkeypatch,
        resume_skills=["Python"],
        required_skills=["PYTHON"],
        skill_context=[{
            "skill": "python",
            "context": "Practical Usage",
            "evidence": "Python project"
        }]
    )

    result = context_aware_matcher.calculate_context_aware_match(
        "Resume", "Job"
    )

    assert result["context_match_score"] == 100
    assert result["matched_skills"] == ["PYTHON"]


def test_skill_details_contain_evidence(monkeypatch):
    setup_mocks(monkeypatch)

    result = context_aware_matcher.calculate_context_aware_match(
        "Resume", "Job"
    )

    python_detail = result["skill_details"][0]

    assert python_detail["skill"] == "Python"
    assert python_detail["context"] == "Practical Usage"
    assert python_detail["score"] == 100
    assert python_detail["evidence"] == "Used Python in projects"


def test_unknown_context_gets_zero_score(monkeypatch):
    setup_mocks(
        monkeypatch,
        resume_skills=["Python"],
        required_skills=["Python"],
        skill_context=[{
            "skill": "Python",
            "context": "Unknown Context",
            "evidence": "Some evidence"
        }]
    )

    result = context_aware_matcher.calculate_context_aware_match(
        "Resume", "Job"
    )

    assert result["context_match_score"] == 0
    assert result["matched_skills"] == ["Python"]
