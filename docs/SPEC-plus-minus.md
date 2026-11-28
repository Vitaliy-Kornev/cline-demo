# Spec: Plus/minus letter grades

## Goal
`letter_grade(percent)` should return plus/minus letter grades instead of plain A–F.

## Scale (lower bound is inclusive)

| Letter | Minimum % |
|--------|-----------|
| A      | 93        |
| A-     | 90        |
| B+     | 87        |
| B      | 83        |
| B-     | 80        |
| C+     | 77        |
| C      | 73        |
| C-     | 70        |
| D+     | 67        |
| D      | 60        |
| F      | below 60  |

## Requirements
1. Boundaries are inclusive: exactly 90.0 is an A-, 89.99 is a B+.
2. Inputs outside 0–100 raise `ValueError`.
3. Keep the scale as data (a table/list), not a long if/elif chain.
4. Add parametrized pytest tests that cover every boundary above.
5. The existing `test_letter_grade_basic` test must keep passing. If you believe one
   of its expectations is wrong under the new scale, stop and explain instead of editing it.

## Out of scope
- Changing how weighted grades are calculated.
- Any CLI or output format changes.
