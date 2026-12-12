# AlgorithmicDNA Project Rules

## 1. Subagent & Thermal Hygiene
- Every batch of parallel Neon (`Model: "inherit"`) workers and every Carbon (`Model: "pro"`) milestone auditor spawned via `invoke_subagent` MUST be cleaned up with `manage_subagents(Action="kill_all")` immediately after its outputs are reconciled. Never allow finished subagents to accumulate across cron iterations.

## 2. Single-Writer Discipline
- Parallel Neon workers may ONLY write draft JSONs to the scratch directory (`scratch/sol_<id>.json`). They must NEVER edit `patterns/`, `patterns/registry.json`, `solutions/`, `scripts/`, or `progress.json`.
- Only the Coordinator reconciles drafts into `solutions/`, updates `progress.json`, runs `py_compile` + `scripts/generate_index.py` + `scripts/validate_solution.py --all`, and creates Git commits.

## 3. Git & Deployment Rules
- Normal 5-problem batches commit atomically on `dev` ONLY (never commit on `main`, never `git push`).
- NEVER stage or modify `Code Interview Cheetsheet.txt`, `Code Interview Cheetsheet.pdf`, or `Code Interview Cheetsheet.pptx`.
- On every 50-problem milestone (`len(completed) % 50 == 0`):
  1. Run 1 read-only Carbon (`pro`) audit writing `reviews/audit_<count>.md`, clean up with `manage_subagents(Action="kill_all")`, and commit on `dev`.
  2. Verify `npx tsc --noEmit && npm run build` passes cleanly.
  3. Publish to Vercel Production (`https://algorithmic-dna.vercel.app`) via:
     `git push origin dev && git checkout main && git merge --no-ff dev -m "[release][web][chore] deploy milestone <count> to Vercel" && git push origin main && git checkout dev`.
