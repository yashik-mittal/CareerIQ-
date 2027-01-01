
import resume_processor.candidate_skill_strength as strength_module


def test_empty_skill_context():
    result = strength_module.calculate_candidate_skill_strength([])

    assert result["overall_strength"] == 0
    assert result["total_skills"] == 0
    assert result["strong_skills"] == []
    assert result["developing_skills"] == []
    assert result["basic_skills"] == []
    assert result["scored_skills"] == []


def test_output_structure():
    result = strength_module.calculate_candidate_skill_strength([])

    expected_keys = {
        "overall_strength",
        "total_skills",
        "strong_skills",
        "developing_skills",
        "basic_skills",
        "scored_skills"
    }

    assert expected_keys.issubset(result.keys())


def test_strong_skill_classification():
    skills = [{
        "skill": "Python",
        "context": "Practical Usage",
        "evidence": "Built Python projects"
    }]

    result = strength_module.calculate_candidate_skill_strength(skills)

    assert result["strong_skills"] == ["Python"]
    assert result["developing_skills"] == []
    assert result["basic_skills"] == []


def test_developing_skill_classification():
    skills = [{
        "skill": "Java",
        "context": "Mentioned in Resume",
        "evidence": "Java listed in resume"
    }]

    result = strength_module.calculate_candidate_skill_strength(skills)

    assert result["developing_skills"] == ["Java"]
    assert result["strong_skills"] == []
    assert result["basic_skills"] == []


def test_basic_skill_classification():
    skills = [{
        "skill": "Machine Learning",
        "context": "Learning Interest",
        "evidence": "Currently learning ML"
    }]

    result = strength_module.calculate_candidate_skill_strength(skills)

    assert result["basic_skills"] == ["Machine Learning"]


def test_total_skills_count():
    skills = [
        {
            "skill": "Python",
            "context": "Practical Usage",
            "evidence": "Python project"
        },
        {
            "skill": "Java",
            "context": "Mentioned in Resume",
            "evidence": "Java listed"
        },
        {
            "skill": "ML",
            "context": "Learning Interest",
            "evidence": "Learning ML"
        }
    ]

    result = strength_module.calculate_candidate_skill_strength(skills)

    assert result["total_skills"] == 3


def test_overall_strength_average():
    skills = [
        {
            "skill": "Python",
            "context": "Practical Usage",
            "evidence": "Python project"
        },
        {
            "skill": "Java",
            "context": "Mentioned in Resume",
            "evidence": "Java listed"
        },
        {
            "skill": "ML",
            "context": "Learning Interest",
            "evidence": "Learning ML"
        }
    ]

    result = strength_module.calculate_candidate_skill_strength(skills)

    assert result["overall_strength"] == 66.67


def test_multiple_skill_categories():
    skills = [
        {
            "skill": "Python",
            "context": "Practical Usage",
            "evidence": "Python project"
        },
        {
            "skill": "Java",
            "context": "Mentioned in Resume",
            "evidence": "Java listed"
        },
        {
            "skill": "ML",
            "context": "Learning Interest",
            "evidence": "Learning ML"
        }
    ]

    result = strength_module.calculate_candidate_skill_strength(skills)

    assert result["strong_skills"] == ["Python"]
    assert result["developing_skills"] == ["Java"]
    assert result["basic_skills"] == ["ML"]


def test_score_threshold_boundaries(monkeypatch):
    monkeypatch.setattr(
        strength_module,
        "calculate_skill_experience_scores",
        lambda skills: [
            {"skill": "Skill80", "experience_score": 80},
            {"skill": "Skill50", "experience_score": 50},
            {"skill": "Skill49", "experience_score": 49}
        ]
    )

    result = strength_module.calculate_candidate_skill_strength([
        {"skill": "Skill80"},
        {"skill": "Skill50"},
        {"skill": "Skill49"}
    ])

    assert result["strong_skills"] == ["Skill80"]
    assert result["developing_skills"] == ["Skill50"]
    assert result["basic_skills"] == ["Skill49"]


def test_scored_skills_preserved():
    skills = [{
        "skill": "Python",
        "context": "Practical Usage",
        "evidence": "Built Python projects"
    }]

    result = strength_module.calculate_candidate_skill_strength(skills)

    assert result["scored_skills"][0]["skill"] == "Python"
    assert result["scored_skills"][0]["experience_score"] == 100
    assert result["scored_skills"][0]["evidence"] == (
        "Built Python projects"
    )
