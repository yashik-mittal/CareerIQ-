
from resume_processor.candidate_evaluator import evaluate_candidate


def sample_result(score=85, matched=None, missing=None):
    return {
        "match_percentage": score,
        "matched_skills": matched if matched is not None else ["Python", "SQL"],
        "missing_skills": missing if missing is not None else ["Power BI"]
    }


def test_strong_candidate_assessment():
    result = evaluate_candidate(
        sample_result(85),
        "Strong Match"
    )

    assert "strong skill match" in result["assessment"]


def test_good_candidate_assessment():
    result = evaluate_candidate(
        sample_result(65),
        "Good Match"
    )

    assert "good foundation" in result["assessment"]


def test_partial_candidate_assessment():
    result = evaluate_candidate(
        sample_result(45),
        "Partial Match"
    )

    assert "partial skill match" in result["assessment"]


def test_low_candidate_assessment():
    result = evaluate_candidate(
        sample_result(25),
        "Low Match"
    )

    assert "significant skill development" in result["assessment"]


def test_candidate_strengths():
    result = evaluate_candidate(
        sample_result(85, ["Python", "SQL"], []),
        "Strong Match"
    )

    assert "The candidate knows Python." in result["strengths"]
    assert "The candidate knows Sql." in result["strengths"]


def test_candidate_improvement_areas():
    result = evaluate_candidate(
        sample_result(50, [], ["Power BI", "Excel"]),
        "Partial Match"
    )

    assert "The candidate should learn Power Bi." in result["improvement_areas"]
    assert "The candidate should learn Excel." in result["improvement_areas"]


def test_final_recommendation_with_missing_skills():
    result = evaluate_candidate(
        sample_result(60, ["Python"], ["SQL", "Power BI"]),
        "Good Match"
    )

    assert result["final_recommendation"] == (
        "Focus on learning Sql, Power Bi to improve your job match."
    )


def test_final_recommendation_without_missing_skills():
    result = evaluate_candidate(
        sample_result(100, ["Python", "SQL"], []),
        "Strong Match"
    )

    assert "all the skills listed" in result["final_recommendation"]


def test_no_matching_skills():
    result = evaluate_candidate(
        sample_result(0, [], ["Python"]),
        "Low Match"
    )

    assert result["strengths"] == [
        "No matching skills were identified."
    ]


def test_no_missing_skills():
    result = evaluate_candidate(
        sample_result(100, ["Python"], []),
        "Strong Match"
    )

    assert result["improvement_areas"] == [
        "No missing skills were identified."
    ]


def test_evaluation_output_structure():
    result = evaluate_candidate(
        sample_result(),
        "Strong Match"
    )

    required_fields = {
        "match_category",
        "assessment",
        "strengths",
        "improvement_areas",
        "final_recommendation"
    }

    assert required_fields.issubset(result.keys())


def test_match_category_is_preserved():
    result = evaluate_candidate(
        sample_result(),
        "Strong Match"
    )

    assert result["match_category"] == "Strong Match"
