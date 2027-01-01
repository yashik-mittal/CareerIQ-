
from unittest.mock import patch

from resume_processor.career_visualizer import (
    visualize_career_recommendations
)


def test_empty_recommendations():
    with patch("builtins.print") as mock_print:
        result = visualize_career_recommendations([])

    assert result is None
    mock_print.assert_called_once_with(
        "No career recommendations available."
    )


@patch("matplotlib.pyplot.show")
@patch("matplotlib.pyplot.savefig")
@patch("seaborn.barplot")
def test_generates_two_charts(
    mock_barplot,
    mock_savefig,
    mock_show
):
    recommendations = [{
        "job_role": "Data Analyst",
        "final_score": 80,
        "skill_score": 85,
        "semantic_score": 75,
        "context_score": 80
    }]

    visualize_career_recommendations(recommendations)

    assert mock_barplot.call_count == 2
    assert mock_savefig.call_count == 2
    assert mock_show.call_count == 2


@patch("matplotlib.pyplot.show")
@patch("matplotlib.pyplot.savefig")
@patch("seaborn.barplot")
def test_saves_expected_chart_files(
    mock_barplot,
    mock_savefig,
    mock_show
):
    recommendations = [{
        "job_role": "Java Developer",
        "final_score": 90,
        "skill_score": 95,
        "semantic_score": 85,
        "context_score": 90
    }]

    visualize_career_recommendations(recommendations)

    saved_files = [
        call.args[0]
        for call in mock_savefig.call_args_list
    ]

    assert "career_match_comparison.png" in saved_files
    assert "career_component_comparison.png" in saved_files


@patch("matplotlib.pyplot.show")
@patch("matplotlib.pyplot.savefig")
@patch("seaborn.barplot")
def test_handles_multiple_recommendations(
    mock_barplot,
    mock_savefig,
    mock_show
):
    recommendations = [
        {
            "job_role": "Data Analyst",
            "final_score": 80,
            "skill_score": 85,
            "semantic_score": 75,
            "context_score": 80
        },
        {
            "job_role": "ML Engineer",
            "final_score": 90,
            "skill_score": 95,
            "semantic_score": 85,
            "context_score": 90
        }
    ]

    visualize_career_recommendations(recommendations)

    assert mock_barplot.call_count == 2
    assert mock_savefig.call_count == 2
