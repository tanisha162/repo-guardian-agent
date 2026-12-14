# Agent Architecture & Guardrails

- Bounded execution: `FileEditorTool` and `TaskTrackerTool` only.
- Never modify target repository source code during audit runs.
