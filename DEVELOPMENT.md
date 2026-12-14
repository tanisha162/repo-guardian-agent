# Development Guide

## Monorepo Packages
- `guardian-sdk`: Core `GuardianAgent`, `ToolRegistry`, `LLMClient`, and `.agents/skills` loader.
- `guardian-tools`: Sandboxed `list_files`, `read_file`, `edit_file`, `run_terminal`, `write_audit_report`.
- `guardian-workspace`: Workspace boundary validation.
- `guardian-server`: FastAPI endpoints (`POST /audit`, `POST /run`).
- `clients/python`: Typed Python client (`GuardianClient`).

## Running Tests
```bash
pytest
```
