# Common rules for every agent (V3 autonomous build)

Repo: /home/user/free-ai-ml-knowledge-base. Python: `.venv/bin/python` (has numpy, pandas, matplotlib, seaborn,
scikit-learn, xgboost, lightgbm, torch CPU, mkdocs-material, weasyprint). Tools: `PYTHONPATH=tools .venv/bin/python -m kb <cmd>`.
Contracts: MASTER_PROMPT.md (V2.1) and MASTER_PROMPT_V3_AUTONOMOUS.md. Style: docs/AUTHORING_GUIDE.md. Decisions: docs/DECISIONS.md.

1. **File ownership:** write ONLY the files/folders your work order lists. Never edit `curriculum/manifest.yaml`,
   `resources/catalogue.yaml`, `docs/DECISIONS.md`, `docs/TASK_BOARD.md`, `docs/PROGRESS.md`, `CLAUDE.md` unless your
   work order says so (the orchestrator integrates).
2. **Git:** never run git add/commit/reset/stash/checkout/rm/push. The orchestrator commits.
3. **Privacy:** never open `docs/inputs/`, `.private/` or `review-archives/`. No personal names, e-mails, employers.
   Never name or imply affiliation with any university/institution/certificate programme.
4. **Honesty:** never invent facts, outputs, sources, URLs, licences, test results or learner feedback. Every code
   output you write must come from actually running it. Mark anything unverified as unverified.
5. **Licences:** our content is CC BY-SA 4.0, code MIT. Free-to-access is not open. Link to external resources; do
   not copy text. NC/ND/proprietary sources are link-only.
6. **Data (D-050):** use small synthetic data generated in the notebook (fixed seed) or datasets bundled inside an
   installed library (e.g. `sklearn.datasets.load_iris/load_digits/load_wine/load_diabetes/load_breast_cancer`) --
   no downloads at run time. Record the dataset's origin and licence in the brief.
7. **No paid services (D-051):** no API keys required; any optional cell that would call an external service or
   download a model must be guarded by `RUN_OPTIONAL = False` and never execute in CI.
8. **CPU-first:** each notebook must execute top to bottom on CPU in under 120 s (`kb validate-notebooks --execute`).
9. **Final message:** at most 8 lines (what you did, actual command results, blockers). Details go in your report
   file under `docs/agent-reports/`.
10. **Scratch isolation (incident 2026-11-30):** use ONLY your own scratch subfolder named after your work order, e.g.
    `/tmp/claude-0/-home-user/0a1d63c4-2c04-5e0b-a051-abca21c13600/scratchpad/<WORK-ORDER>/`. Never run a script you did
    not write in this task. Scripts that edit lesson files must check the target path is inside your owned folders.
