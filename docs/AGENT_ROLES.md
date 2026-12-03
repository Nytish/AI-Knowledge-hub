# Agent roles, execution policy and context design (deliverables E and F)

## 1. Capability assessment (what this Claude Code session actually has)
| Capability | Available now? | Evidence / note |
|---|---|---|
| Subagents (Agent tool) | Yes (exercised) | Types listed in this session: general-purpose, Explore, Plan, claude-code-guide, web-fetch, statusline-setup, others. Used in Milestone 0 for one independent review (see PROGRESS). |
| Skills (Skill tool) | Yes | `.claude/skills/lesson-writer/SKILL.md` created in Milestone 1 in the standard SKILL.md format; **loading it in a fresh session opened on this repository is not yet tested** (this session started outside the repo). |
| Task tracking tools | Yes (TaskCreate etc.) | Session-local; the durable record is `docs/TASK_BOARD.md`, not the session tools. |
| Worktrees | Available, not exercised (EnterWorktree) | Only worth using if two agents must edit overlapping trees; default is disjoint file ownership. |
| Persistent memory across sessions | No (container is ephemeral) | Hence repo-based state (s4). |
| Git remote / GitHub MCP | No | No remote; GitHub MCP failed to connect (proxy). Nothing can be pushed or tested on GitHub. |
| Network | Partial | Probed: PyPI HTTP 200; github.com HTTP 400 via proxy; Colab no response (000). |
| Colab execution | No | Notebook QA must run in a pinned local/CI Python environment. |
No "agent framework" is built: roles below are task contracts executed with the supported tools.

## 2. Roles (from MP s4) with file ownership
| Agent | Owns (write) | Reads | Never |
|---|---|---|---|
| 0 Orchestrator | `docs/TASK_BOARD.md PROGRESS.md CONTEXT_HANDOFF.md DECISIONS.md decisions/`, integration | everything | merges unreviewed diffs |
| 1 Curriculum Researcher | `curriculum/`, `docs/agent-reports/curriculum-*` | BUILD_PLAN | invents syllabus mappings |
| 2 Resource Researcher | `resources/` | catalogue, brief | calls free "open" |
| 3 Lesson Author | `content/<lesson>/lesson.md` for the assigned lesson | approved brief, templates | self-approves; invents sources/links |
| 4 Notebook Engineer | `content/<lesson>/notebook.ipynb`, `quiz.yaml` | approved lesson | merges unexecuted notebooks |
| 5 Educational Reviewer | `docs/agent-reports/review-<lesson>.md` | lesson+notebook (read-only) | edits the author's files |
| 6 Platform Engineer | `site/` (Milestone 3+) | manifest/content | starts before pilot validated |
| 7 DevOps/CI | `.github/`, `tools/ci/` | all | deploys without human gate |
| 8 QA | `docs/agent-reports/qa-*`, test evidence | everything (read-only except reports) | trusts assumptions |
| 9 Governance & Accessibility | `docs/agent-reports/governance-*` | everything | gives legal advice |

## 3. Execution policy
- **Parallel** only for independent work with disjoint outputs (e.g. resource research vs. template drafting).
- **Sequential** for the lesson pipeline: approved brief -> Author -> Notebook Engineer -> automated checks -> Educational Reviewer -> QA -> owner review.
- **Human-gated:** public release, licence changes, architecture changes, destructive operations, external commitments, repo creation, domain/service purchase.
- Author != reviewer. The orchestrator inspects actual diffs before integration.
- **Handoff record** (every agent): task ID, objective, inputs, files changed, findings, evidence/references, tests run + results, limitations, unresolved issues, next action. Stored under `docs/agent-reports/<task-id>.md` (template: `docs/agent-reports/_HANDOFF_TEMPLATE.md`).
- Subagent cost discipline: small bounded prompts (task ID, file list, acceptance criteria) rather than whole-repo context.

## 4. Context-window and persistent-state design
The repository is the memory. Read order at session start: `CLAUDE.md` -> `docs/CONTEXT_HANDOFF.md` -> `docs/TASK_BOARD.md` -> `docs/PROGRESS.md` (tail) -> only the files the current task names.
- `CLAUDE.md`: <= ~60 lines of always-true rules and pointers.
- One lesson = one directory = one task context (a change to M01-L03 never loads other lessons; the manifest is the index).
- Big artefacts (matrix, manifest) are queried by script/grep, not read whole.
- State is updated *after each task*: task board row, progress entry, handoff, with evidence (command + result), never "done" from memory.
- `scripts/context_status.py` is **not** built now; propose later only if the board/handoff become hard to maintain by hand.

## 5. Project agent definitions (Milestone 1)
`.claude/agents/educational-reviewer.md`, `technical-qa.md`, `notebook-engineer.md`, `resource-researcher.md` (read-only reviewers write only their reports). Milestone 1 used two parallel subagents with disjoint files (resource catalogue P1-08; contributor docs P1-13) and one sequential independent reviewer (P1-17).
