
from resume_processor.skill_statistics import generate_skill_statistics


def test_total_skills():
    data = {
        "Programming": ["Java", "Python"],
        "Database": ["SQL"]
    }

    result = generate_skill_statistics(data)

    assert result["total_skills"] == 3


def test_category_counts():
    data = {
        "Programming": ["Java", "Python"],
        "Database": ["SQL", "MySQL"]
    }

    result = generate_skill_statistics(data)

    assert result["category_counts"] == {
        "Programming": 2,
        "Database": 2
    }


def test_category_percentages():
    data = {
        "Programming": ["Java", "Python"],
        "Database": ["SQL", "MySQL"]
    }

    result = generate_skill_statistics(data)

    assert result["category_percentages"] == {
        "Programming": 50.0,
        "Database": 50.0
    }


def test_strongest_category():
    data = {
        "Programming": ["Java", "Python", "C++"],
        "Database": ["SQL"]
    }

    result = generate_skill_statistics(data)

    assert result["strongest_category"] == "Programming"


def test_empty_input():
    result = generate_skill_statistics({})

    assert result["total_skills"] == 0
    assert result["category_counts"] == {}
    assert result["category_percentages"] == {}
    assert result["strongest_category"] == "No Skills Found"


def test_category_with_empty_skills():
    data = {
        "Programming": [],
        "Database": []
    }

    result = generate_skill_statistics(data)

    assert result["total_skills"] == 0
    assert result["category_percentages"] == {
        "Programming": 0,
        "Database": 0
    }


def test_percentage_rounding():
    data = {
        "Programming": ["Java", "Python"],
        "Database": ["SQL"]
    }

    result = generate_skill_statistics(data)

    assert result["category_percentages"]["Programming"] == 66.67
    assert result["category_percentages"]["Database"] == 33.33
