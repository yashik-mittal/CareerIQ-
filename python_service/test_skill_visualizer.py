
from unittest.mock import MagicMock, patch

from resume_processor.skill_visualizer import visualize_skill_profile


def test_empty_category_counts():
    with patch("builtins.print") as mock_print:
        result = visualize_skill_profile({"category_counts": {}})

    assert result is None
    mock_print.assert_called_once_with(
        "No skills available for visualization."
    )


@patch("matplotlib.pyplot.show")
@patch("matplotlib.pyplot.savefig")
@patch("matplotlib.pyplot.tight_layout")
@patch("seaborn.barplot")
@patch("matplotlib.pyplot.subplots")
def test_generates_skill_charts(
    mock_subplots,
    mock_barplot,
    mock_tight_layout,
    mock_savefig,
    mock_show
):
    mock_axes = [MagicMock(), MagicMock()]
    mock_figure = MagicMock()

    mock_subplots.return_value = (mock_figure, mock_axes)

    statistics = {
        "category_counts": {
            "Programming": 3,
            "Database": 2
        }
    }

    result = visualize_skill_profile(statistics)

    assert result is None
    mock_axes[0].pie.assert_called_once()
    mock_barplot.assert_called_once()
    mock_savefig.assert_called_once_with(
        "candidate_skill_analysis.png",
        dpi=300
    )
    mock_show.assert_called_once()


@patch("matplotlib.pyplot.show")
@patch("matplotlib.pyplot.savefig")
@patch("matplotlib.pyplot.tight_layout")
@patch("seaborn.barplot")
@patch("matplotlib.pyplot.subplots")
def test_uses_correct_category_data(
    mock_subplots,
    mock_barplot,
    mock_tight_layout,
    mock_savefig,
    mock_show
):
    mock_axes = [MagicMock(), MagicMock()]
    mock_subplots.return_value = (MagicMock(), mock_axes)

    statistics = {
        "category_counts": {
            "Programming": 4,
            "Database": 2,
            "Data Science": 3
        }
    }

    visualize_skill_profile(statistics)

    mock_axes[0].pie.assert_called_once_with(
        [4, 2, 3],
        labels=["Programming", "Database", "Data Science"],
        autopct="%1.1f%%",
        startangle=90
    )

    mock_barplot.assert_called_once_with(
        x=[4, 2, 3],
        y=["Programming", "Database", "Data Science"],
        ax=mock_axes[1]
    )
