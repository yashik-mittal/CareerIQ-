
from resume_processor.profile_extractor import extract_candidate_profile


def test_extract_candidate_name():
    text = """
    Rahul Sharma
    Email: rahul@example.com
    """
    profile = extract_candidate_profile(text)

    assert profile["name"] == "Rahul Sharma"


def test_extract_email():
    text = """
    Rahul Sharma
    Email: rahul@example.com
    """
    profile = extract_candidate_profile(text)

    assert profile["email"] == "rahul@example.com"


def test_extract_phone_number():
    text = """
    Rahul Sharma
    Phone: +91 9876543210
    """
    profile = extract_candidate_profile(text)

    assert profile["phone"] == "+91 9876543210"


def test_extract_education():
    text = """
    Rahul Sharma
    Education:
    B.Tech Computer Science
    """
    profile = extract_candidate_profile(text)

    assert "B.Tech Computer Science" in profile["education"]


def test_extract_experience():
    text = """
    Rahul Sharma
    Experience:
    Python Developer Intern at ABC Company

    Projects:
    Career Intelligence Platform
    """
    profile = extract_candidate_profile(text)

    assert "Python Developer Intern at ABC Company" in profile["experience"]


def test_extract_projects():
    text = """
    Rahul Sharma
    Projects:
    Career Intelligence Platform
    E-commerce Analysis

    Technical Skills:
    Python
    """
    profile = extract_candidate_profile(text)

    assert "Career Intelligence Platform" in profile["projects"]
    assert "E-commerce Analysis" in profile["projects"]


def test_missing_information():
    text = "Rahul Sharma"

    profile = extract_candidate_profile(text)

    assert profile["name"] == "Rahul Sharma"
    assert profile["email"] == "Not Found"
    assert profile["phone"] == "Not Found"
    assert profile["education"] == []
    assert profile["experience"] == []
    assert profile["projects"] == []


def test_empty_resume():
    profile = extract_candidate_profile("")

    assert profile["name"] == "Not Found"
    assert profile["email"] == "Not Found"
    assert profile["phone"] == "Not Found"
    assert profile["education"] == []
    assert profile["experience"] == []
    assert profile["projects"] == []


def test_profile_output_structure():
    profile = extract_candidate_profile("Rahul Sharma")

    required_fields = {
        "name",
        "email",
        "phone",
        "education",
        "experience",
        "projects"
    }

    assert required_fields.issubset(profile.keys())


def test_phone_without_country_code():
    text = """
    Rahul Sharma
    Phone: 9876543210
    """
    profile = extract_candidate_profile(text)

    assert profile["phone"] == "9876543210"
