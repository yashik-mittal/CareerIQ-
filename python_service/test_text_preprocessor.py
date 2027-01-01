
from resume_processor.text_preprocessor import clean_resume_text


def test_removes_extra_spaces():
    assert clean_resume_text("Python    Java") == "Python Java"


def test_removes_extra_tabs():
    assert clean_resume_text("Python\t\tJava") == "Python Java"


def test_strips_line_spaces():
    assert clean_resume_text("  Python  \n  Java  ") == "Python\nJava"


def test_reduces_multiple_blank_lines():
    assert clean_resume_text("Python\n\n\n\nJava") == "Python\n\nJava"


def test_removes_leading_and_trailing_whitespace():
    assert clean_resume_text("  Python and Java  ") == "Python and Java"


def test_preserves_normal_line_breaks():
    assert clean_resume_text("Python\nJava\nSQL") == "Python\nJava\nSQL"


def test_empty_input():
    assert clean_resume_text("") == ""


def test_bullet_symbol_replacement():
    result = clean_resume_text("• Python\n• Java")

    assert "Python" in result
    assert "Java" in result
    assert "•" not in result
