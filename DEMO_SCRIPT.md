# Cline Live Demo — Run Sheet (2–3 min)

**What you're showing:** Research → Plan → Implement with a coding agent, with a human
approving every step. Each beat maps to a lecture from the course.

| Beat | Time | What happens | Course concept |
|------|------|--------------|----------------|
| 0 | 0:00 | Show the repo, `.clinerules`, and one red test | Context engineering |
| 1 | 0:20 | **Plan mode**: Cline researches and proposes a plan | Research-Plan-Implement, Spec-driven |
| 2 | 1:10 | **Act mode**: approve edits + the `pytest` command | Harness and loop engineering |
| 3 | 2:10 | Green tests, run the CLI, show a checkpoint | Human oversight and code review |

---

## Before class (do all of this the night before)

1. Install Cline in VS Code (Extensions → search "Cline") and sign in or add an API key.
   Pick a fast, capable model; this demo was designed for a model in the Claude Sonnet class.
2. Unzip this folder and open it in VS Code. Run in the terminal:
   ```bash
   python -m pip install pytest
   python -m pytest -q          # expect: 1 failed, 7 passed
   ```
3. Cline settings: **auto-approve OFF** for edits and commands, so the audience sees each
   approval. (Allowing file *reads* is fine; it saves time.)
4. Do a full dry run, then reset (see "Reset" below).
5. **Record your dry run** (QuickTime / OBS / Zoom recording). This is your backup if
   Wi-Fi or the API fails.
6. Increase the VS Code font size (Cmd/Ctrl +) so the back row can read it.

## Reset between runs
```bash
git checkout main && git reset --hard && git clean -fd
```
Also click "New Task" in Cline so the old conversation isn't in context.

## Fallback if the live run fails
```bash
git checkout solution
python -m pytest -q             # 26 passed
```
Then walk through `git diff main solution` and say: "Here's what it produced in my dry run."

---

## Beat 0 — Set the scene (≈20 s)

Show three things, quickly:
- `tests/test_grades.py`, run `python -m pytest -q`, and point to **1 failed**.
- `.clinerules`: *"This is context engineering. The rules file is loaded into every
  task. Note the guardrail: never weaken a test to make it pass."*
- `docs/SPEC-plus-minus.md`: *"And this is a spec, which is spec-driven development. The agent
  works from a written contract, not from vibes."*

## Beat 1 — Plan mode (≈50 s)

Toggle Cline to **Plan**. Paste:

> Read the code in `gradebook/`, the tests, and `docs/SPEC-plus-minus.md`.
> 1. Explain why `test_ungraded_category_is_excluded_and_weights_renormalize` fails.
> 2. Propose a plan to fix it AND implement the spec.
> Don't write any code yet.

While it works, say:
- *"It's reading files, which is the research step. Each file read is a tool call the harness makes."*
- When the plan appears: *"Here it decided to renormalize the weights rather than
  count the Final as zero. That's a design decision, and Plan mode is where I get to
  agree or push back before any code exists."*

Optional push-back (good if you have time): *"Also make sure an empty course raises
a clear error."*

## Beat 2 — Act mode (≈60 s)

Toggle to **Act**. Type: `Looks good, go ahead.`

- Each file edit shows as a **diff you approve**. Say: *"I'm the code reviewer. Nothing
  touches my repo without my click."*
- When it asks to run `python -m pytest -q`, say: *"Now it wants to run a command
  on my machine. That's the riskiest permission, which is why I keep it on manual."* Approve it.
- If a test fails and it fixes and reruns: **great**. *"That's the agent loop: act, observe,
  correct."* This is the moment to slow down and point it out.

## Beat 3 — Verify and roll back (≈30 s)

- Show `26 passed` (or whatever count it reached) and run:
  ```bash
  python -m gradebook data/sample.json
  ```
  Expected output: `GenAI for Software Engineering: 88.5% (B+)`
  *(Before the fix, this crashed with ZeroDivisionError.)*
- Hover a step in the Cline chat and point to **checkpoints** (Compare / Restore).
  *"If I didn't like any of this, one click puts my workspace back to that point."*
- Point at the **cost/token counter** in the task header: *"I can see exactly what this
  cost. That kind of transparency is the point of this tool."*

**Closing line:** *"The agent wrote the code, but I set the context, approved the plan,
reviewed every diff, and verified the tests. I'm still the engineer."*

---

## Likely Q&A

- **How is this different from Copilot autocomplete?** Autocomplete suggests the next
  lines. An agent plans, edits several files, runs commands, and iterates on the results.
- **How is it different from Claude Code / Cursor?** It's open source (Apache 2.0) and
  model-agnostic. You bring the model, including local models.
- **What if it tries to delete the failing test?** That's what the `.clinerules`
  guardrail and manual approval are for. Rules make a good outcome more likely, and
  review is what actually guarantees it.
- **Isn't auto-approve faster?** Yes. You trade oversight for speed. That might be OK in a
  sandbox or CI with good tests, but it's risky on your real machine.
- **Data privacy?** Your code is sent to whichever model provider you pick. For
  sensitive code, use a local model (Ollama / LM Studio) or an approved provider.
