
import pytest

from resume_processor.semantic_matcher import calculate_semantic_similarity


def test_identical_text_returns_100_percent():
    text = "Python Java SQL machine learning"

    result = calculate_semantic_similarity(text, text)

    assert result == 100.0


def test_empty_resume_returns_zero():
    result = calculate_semantic_similarity(
        "",
        "Python developer with SQL experience"
    )

    assert result == 0.0


def test_empty_job_description_returns_zero():
    result = calculate_semantic_similarity(
        "Python developer with SQL experience",
        ""
    )

    assert result == 0.0


def test_both_empty_texts_return_zero():
    result = calculate_semantic_similarity("", "")

    assert result == 0.0


def test_whitespace_only_text_returns_zero():
    result = calculate_semantic_similarity(
        "   ",
        "Python developer"
    )

    assert result == 0.0


def test_unrelated_text_returns_zero():
    result = calculate_semantic_similarity(
        "Python Java SQL programming",
        "Cooking gardening painting"
    )

    assert result == 0.0


def test_similar_text_returns_positive_score():
    result = calculate_semantic_similarity(
        "Python developer with SQL database experience",
        "Python developer skilled in SQL databases"
    )

    assert result > 0


def test_similarity_score_is_within_valid_range():
    result = calculate_semantic_similarity(
        "Python Java SQL machine learning",
        "Python developer with Java and SQL experience"
    )

    assert 0 <= result <= 100


def test_similarity_score_is_rounded_to_two_decimals():
    result = calculate_semantic_similarity(
        "Python Java SQL machine learning",
        "Python developer with Java and SQL experience"
    )

    assert result == round(result, 2)


def test_stop_words_are_handled():
    result = calculate_semantic_similarity(
        "Python is used for data analysis",
        "Python is useful for data analysis"
    )

    assert result > 0


def test_invalid_non_string_input_raises_error():
    with pytest.raises(AttributeError):
        calculate_semantic_similarity(
            None,
            "Python developer"
        )
