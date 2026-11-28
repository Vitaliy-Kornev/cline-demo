"""Usage: python -m gradebook data/sample.json"""

import json
import sys

from .grades import Category, letter_grade, weighted_grade


def main(path: str) -> None:
    with open(path) as f:
        raw = json.load(f)
    categories = [Category(**c) for c in raw["categories"]]
    percent = weighted_grade(categories)
    print(f"{raw['course']}: {percent}% ({letter_grade(percent)})")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/sample.json")
