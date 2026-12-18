# Rule: Autonomous Skill Selection (auto-skills.md)

## 1. Policy

AI assistants working in this repository MUST proactively select, read the corresponding `SKILL.md` file, and apply the appropriate skill workflow based on the active task without waiting for the user to type a slash command or skill name.

## 2. Precedence Rule

`AGENTS.md` Prime Directives ALWAYS override any conflicting instruction in any skill:
1. NEVER touch, read, create, edit, or stage `PROJECT-HANDOVER.md`.
2. NO decorative emojis and NO AI praise/sycophancy in code, UI, logs, or docs.
3. DO NOT restore deleted legacy code (`learning/`, `master/backend/src/year4-extensions/`, `master/backend/src/integrations/`, `cms_database`, `modules/legal/`).
4. Record every change in BOTH `docs/PROJECT-DEVELOPMENT-LOG.md` and `docs/PROJECT-DEVELOPMENT-LOG.html`.
5. Enforce Backend-First Security & Workspace Isolation, Incremental Module Delivery, and AI Anti-Data-Leakage rules.

## 3. Autonomous Skill Routing Table

| Task Context / Trigger | Skills to Load & Apply Automatically | Purpose |
| :--- | :--- | :--- |
| Session start, PC migration, environment setup | `draftly-portable`, `task-observer` | Verify workspace readiness, environment setup, and log reusable observations |
| Building a new feature or module | `lean-build`, `ponytail` | Keep scope tight, reuse existing code, follow YAGNI and minimal code |
| Root-cause debugging of ambiguous failures | `investigate-first` | Gather evidence and rank hypotheses before modifying code |
| Narrow bug fix or small behavior change | `surgical-patch` | Fix at the narrowest responsible layer with regression tests |
| Behavior-preserving code restructuring | `safe-refactor` | Extract or consolidate safely with verification bracketing edits |
| PostgreSQL / Alembic / API schema migration | `migration` | Ensure reversible, compatibility-safe transitions with rollback proof |
| Building Web UI (React + Vite + Tailwind + shadcn/ui) | `ui-styling`, `design-system`, `ui-ux-pro-max` | Apply Jira-inspired layout, tokens, accessible components, and UX guidelines |
| Polishing UI that looks generic or AI-templated | `ui-unslop`, `design-taste-frontend` | Remove formulaic AI styling while preserving behavior and accessibility |
| Creating architecture, ERD, sequence, or workflow diagrams | `diagram-design` | Generate clean editorial HTML/SVG or technical diagrams |
| Reviewing diffs, auditing codebase, final verification | `ponytail-review`, `ponytail-audit`, `caveman-review`, `verify-and-stop` | Check correctness, security, load safety, bloat, and acceptance proof |
| Writing or editing Thai/English prose and reports | `humanizer` | Keep documentation natural and free of AI writing tells |
| Creating HTML presentations for project defense | `slides` | Build responsive HTML + Chart.js presentations |
| Writing Git commit messages | `caveman-commit` | Produce concise Conventional Commits focused on intent |
| Managing ML datasets or models on Hugging Face (if used) | `hf-cli` | Download/upload datasets or models cleanly via `hf` CLI |
