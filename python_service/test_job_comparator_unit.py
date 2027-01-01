
from resume_processor.job_comparator import compare_all_job_roles
from resume_processor.job_config import get_available_roles


def test_comparison_returns_list():
    results = compare_all_job_roles(["Python", "SQL", "Java"])

    assert isinstance(results, list)
    assert len(results) > 0


def test_all_available_roles_are_compared():
    results = compare_all_job_roles(["Python", "SQL"])

    available_roles = get_available_roles()

    compared_roles = [
        result["job_role"] for result in results
    ]

    assert set(compared_roles) == set(available_roles)


def test_comparison_result_structure():
    results = compare_all_job_roles(["Python", "SQL"])

    required_fields = {
        "job_role",
        "match_percentage",
        "matched_skills",
        "missing_skills"
    }

    for result in results:
        assert required_fields.issubset(result.keys())


def test_match_percentage_is_valid():
    results = compare_all_job_roles(["Python", "SQL"])

    for result in results:
        percentage = result["match_percentage"]

        assert 0 <= percentage <= 100


def test_results_are_sorted_by_match_percentage():
    results = compare_all_job_roles(["Python", "SQL", "Java"])

    percentages = [
        result["match_percentage"] for result in results
    ]

    assert percentages == sorted(percentages, reverse=True)


def test_matched_and_missing_skills_are_lists():
    results = compare_all_job_roles(["Python", "SQL"])

    for result in results:
        assert isinstance(result["matched_skills"], list)
        assert isinstance(result["missing_skills"], list)


def test_empty_resume_skills():
    results = compare_all_job_roles([])

    assert isinstance(results, list)

    for result in results:
        assert result["match_percentage"] == 0
