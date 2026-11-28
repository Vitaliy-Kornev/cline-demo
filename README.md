# gradebook — a tiny Cline demo repo

A small Python library that computes a weighted course grade.

```bash
python -m pip install pytest      # only dependency
python -m pytest -q               # one test fails on purpose
python -m gradebook data/sample.json
```

Known issues (left in on purpose for the demo):
- A category with no scores yet (e.g. the Final, mid-semester) crashes the calculation.
- Letter grades have no plus/minus. See `docs/SPEC-plus-minus.md`.

See `DEMO_SCRIPT.md` for the presentation run-through.
