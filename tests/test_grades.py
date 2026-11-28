import pytest

from gradebook import Category, category_average, letter_grade, weighted_grade


def test_category_average():
    assert category_average(Category("HW", 0.5, [80, 90, 100])) == 90


def test_weighted_grade_all_categories_graded():
    cats = [
        Category("Homework", 0.4, [90, 80]),  # 85
        Category("Exams", 0.6, [70]),  # 70
    ]
    assert weighted_grade(cats) == 76.0


def test_ungraded_category_is_excluded_and_weights_renormalize():
    """Mid-semester, the Final has no scores yet. It should not count as 0,
    and it should not crash. Remaining weights are scaled up to sum to 1."""
    cats = [
        Category("Homework", 0.4, [90, 80]),  # 85
        Category("Exams", 0.3, [70]),  # 70
        Category("Final", 0.3, []),  # not taken yet
    ]
    # (85*0.4 + 70*0.3) / 0.7 = 78.571...
    assert weighted_grade(cats) == pytest.approx(78.57)


@pytest.mark.parametrize(
    "percent, expected",
    [(95, "A"), (85, "B"), (75, "C"), (65, "D"), (10, "F")],
)
def test_letter_grade_basic(percent, expected):
    assert letter_grade(percent) == expected
