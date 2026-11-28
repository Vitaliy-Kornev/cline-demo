"""Core grade calculations for a single course."""

from dataclasses import dataclass, field


@dataclass
class Category:
    """A graded category, e.g. Homework worth 40% of the course."""

    name: str
    weight: float  # fraction of the final grade; all weights sum to 1.0
    scores: list[float] = field(default_factory=list)  # percentages, 0-100


def category_average(category: Category) -> float:
    """Average percentage for one category."""
    return sum(category.scores) / len(category.scores)


def weighted_grade(categories: list[Category]) -> float:
    """Weighted course percentage, rounded to 2 decimals."""
    total = 0.0
    for category in categories:
        total += category_average(category) * category.weight
    return round(total, 2)


def letter_grade(percent: float) -> str:
    """Convert a percentage to a letter grade (A-F, no plus/minus yet)."""
    if percent >= 90:
        return "A"
    if percent >= 80:
        return "B"
    if percent >= 70:
        return "C"
    if percent >= 60:
        return "D"
    return "F"
