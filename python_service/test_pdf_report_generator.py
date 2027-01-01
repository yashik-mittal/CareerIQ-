
from resume_processor.pdf_report_generator import (
    generate_dashboard_pdf_report,
    generate_pdf_report
)


def sample_analysis_data():
    return {
        "filename": "sample_resume.pdf",

        "candidate_profile": {
            "name": "Rahul Sharma",
            "email": "rahul@example.com",
            "phone": "9876543210"
        },

        "total_skills": 3,
        "extracted_skills": ["Python", "SQL", "Pandas"],

        "categorized_skills": {
            "Programming": ["Python"],
            "Data Analysis": ["SQL", "Pandas"]
        },

        "skill_statistics": {
            "strongest_category": "Data Analysis",
            "category_percentages": {
                "Programming": 33.33,
                "Data Analysis": 66.67
            }
        },

        "skill_strength": {
            "overall_strength": 75,
            "strong_skills": ["Python"],
            "developing_skills": ["SQL"],
            "basic_skills": ["Pandas"]
        },

        "career_recommendations": [
            {
                "job_role": "Data Analyst",
                "match_percentage": 80,
                "matched_skills": ["Python", "SQL"],
                "missing_skills": ["Power BI"]
            }
        ],

        "best_match": {
            "job_role": "Data Analyst",
            "match_percentage": 80,
            "matched_skills": ["Python", "SQL"],
            "missing_skills": ["Power BI"]
        },

        "learning_recommendations": [
            {
                "skill": "Power BI",
                "priority": "High",
                "topics": "Power Query, DAX",
                "duration": "3-4 weeks"
            }
        ],

        "roadmap_summary": {
            "target_role": "Data Analyst",
            "total_skills_to_learn": 1,
            "high_priority_skills": 1,
            "medium_priority_skills": 0
        },

        "evaluation": {
            "assessment": "Good Candidate",
            "strengths": ["Python", "SQL"],
            "improvement_areas": ["Power BI"],
            "final_recommendation": "Continue learning."
        }
    }


def test_generate_pdf_returns_bytes():
    result = generate_dashboard_pdf_report(sample_analysis_data())

    assert isinstance(result, bytes)
    assert result.startswith(b"%PDF")


def test_generate_pdf_creates_file(tmp_path):
    output_file = tmp_path / "career_report.pdf"

    result = generate_dashboard_pdf_report(
        sample_analysis_data(),
        str(output_file)
    )

    assert result == str(output_file)
    assert output_file.exists()
    assert output_file.stat().st_size > 0


def test_generate_pdf_with_empty_data():
    result = generate_dashboard_pdf_report({})

    assert isinstance(result, bytes)
    assert result.startswith(b"%PDF")


def test_invalid_analysis_data_raises_error():
    try:
        generate_dashboard_pdf_report("invalid data")
        assert False, "Expected ValueError"
    except ValueError as error:
        assert str(error) == "Analysis data must be a dictionary."


def test_generate_pdf_with_missing_sections():
    data = {
        "filename": "resume.pdf",
        "candidate_profile": {
            "name": "Rahul Sharma"
        }
    }

    result = generate_dashboard_pdf_report(data)

    assert isinstance(result, bytes)
    assert result.startswith(b"%PDF")


def test_generate_pdf_with_string_career_recommendation():
    data = sample_analysis_data()

    data["career_recommendations"] = [
        "Data Analyst",
        "Java Developer"
    ]

    result = generate_dashboard_pdf_report(data)

    assert isinstance(result, bytes)
    assert result.startswith(b"%PDF")


def test_backward_compatible_pdf_generator(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    result = generate_pdf_report(
        candidate_profile={
            "name": "Rahul Sharma",
            "email": "rahul@example.com"
        },
        resume_skills=["Python", "SQL"],
        job_skills=["Python", "SQL", "Power BI"],
        result={
            "job_role": "Data Analyst",
            "match_percentage": 66.67,
            "matched_skills": ["Python", "SQL"],
            "missing_skills": ["Power BI"]
        },
        match_category="Moderate Match",
        recommendations=[],
        evaluation={}
    )

    assert result == "job_match_report.pdf"

    output_file = tmp_path / "job_match_report.pdf"

    assert output_file.exists()
    assert output_file.stat().st_size > 0
