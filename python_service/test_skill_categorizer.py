
from resume_processor.skill_categorizer import (
    categorize_skills,
    SKILL_CATEGORIES
)


def test_python_is_categorized_as_programming_language():
    result = categorize_skills(["Python"])

    assert result["Programming Languages"] == ["Python"]


def test_java_is_categorized_as_programming_language():
    result = categorize_skills(["Java"])

    assert result["Programming Languages"] == ["Java"]


def test_sql_is_categorized_as_database():
    result = categorize_skills(["SQL"])

    assert result["Databases"] == ["SQL"]


def test_machine_learning_is_categorized_correctly():
    result = categorize_skills(["Machine Learning"])

    assert result["Data Science & AI"] == ["Machine Learning"]


def test_power_bi_is_categorized_as_visualization():
    result = categorize_skills(["Power BI"])

    assert result["Visualization & BI"] == ["Power BI"]


def test_react_is_categorized_as_framework():
    result = categorize_skills(["React"])

    assert result["Frameworks"] == ["React"]


def test_git_is_categorized_as_development_tool():
    result = categorize_skills(["Git"])

    assert result["Development Tools"] == ["Git"]


def test_html_is_categorized_as_web_technology():
    result = categorize_skills(["HTML"])

    assert result["Web Technologies"] == ["HTML"]


def test_unknown_skill_is_added_to_other_skills():
    result = categorize_skills(["Cybersecurity"])

    assert result["Other Skills"] == ["Cybersecurity"]


def test_skill_matching_is_case_insensitive():
    result = categorize_skills(["python", "JAVA"])

    assert result["Programming Languages"] == ["python", "JAVA"]


def test_multiple_categories_are_created():
    skills = ["Python", "SQL", "Machine Learning", "React"]

    result = categorize_skills(skills)

    assert result["Programming Languages"] == ["Python"]
    assert result["Databases"] == ["SQL"]
    assert result["Data Science & AI"] == ["Machine Learning"]
    assert result["Frameworks"] == ["React"]


def test_empty_skill_list_returns_empty_dictionary():
    result = categorize_skills([])

    assert result == {}


def test_empty_categories_are_removed():
    result = categorize_skills(["Python"])

    assert "Programming Languages" in result
    assert "Databases" not in result
    assert "Frameworks" not in result


def test_all_defined_categories_are_valid():
    expected_categories = {
        "Programming Languages",
        "Programming Concepts",
        "Databases",
        "Data Science & AI",
        "Visualization & BI",
        "Frameworks",
        "Development Tools",
        "Web Technologies"
    }

    assert set(SKILL_CATEGORIES.keys()) == expected_categories
