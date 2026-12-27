<div align="center">

# 🛡️ RepoGuardian

**Modular Software Engineering & Code Audit Agent SDK**

Autonomous LLM tool-calling agent built across **4 modular Python packages** with **sandboxed workspace guardrails**, **reusable Markdown skills**, a **FastAPI v0.2.0 server**, and a lightweight **Python client**.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.2.0-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![OpenRouter](https://img.shields.io/badge/LLM-OpenRouter-171717?style=for-the-badge)](https://openrouter.ai/)
[![Pytest](https://img.shields.io/badge/Tested_with-Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)](https://pytest.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-10B981?style=for-the-badge)](./LICENSE)

<br />

<img src="./assets/repoguardian_demo.gif" alt="RepoGuardian showcase — 4-package SWE Agent SDK, LLM tool-calling loop, reusable skills, and sandboxed guardrails" width="100%" />

<sub><em>Watch the full video file: <a href="./assets/repoguardian_demo.webm">assets/repoguardian_demo.webm</a></em></sub>

</div>

---

## 📌 Overview

**RepoGuardian** is a lightweight, zero-bloat software engineering agent SDK that lets an LLM inspect repositories, read and edit files, run safe shell commands, and generate structured `CODE_AUDIT.md` reports via OpenAI-compatible **tool calling** (`OpenRouter`). It ships as 4 cleanly separated packages (`guardian-sdk`, `guardian-tools`, `guardian-workspace`, and `guardian-server`), a `GuardianClient` Python SDK, a CLI script, and reusable `.agents/skills/` playbooks.

---

## ✨ Key Capabilities

- **🧠 Custom Tool-Calling Agent Loop (`guardian-sdk`):** `GuardianAgent` orchestrates multi-step reasoning (`max_steps=15`), conversation history, tool dispatch, and dynamic skill injection using stdlib `urllib` (`LLMClient`) — no heavy framework lock-in.
- **🧰 Auto-Schema `ToolRegistry`:** Automatically generates OpenAI-compatible JSON function schemas from Python function signatures and docstrings via `inspect.signature`.
- **🛡️ Sandboxed Workspace Guardrails (`guardian-tools`):**
  - `_safe_path()` blocks path traversal outside the target workspace using `os.path.commonpath`.
  - `BLOCKED_COMMANDS` rejects destructive shell commands (`rm -rf`, `del /s`, `format `, `shutdown`, `mkfs`, `rmdir /s`) with a 30s timeout and output cap.
- **🧩 Reusable Agent Skills (`.agents/skills/`):** Dynamically loads Markdown playbooks into the system prompt:
  - `code-audit.md` — non-destructive repository audit writing findings to `CODE_AUDIT.md`.
  - `bug-fix.md` — locate target, apply minimal edits via `edit_file`, verify with `pytest`.
- **⚡ FastAPI Server (`guardian-server` v0.2.0):** Exposes 3 REST endpoints:
  - `GET /` — service health check & registered endpoints.
  - `POST /audit` — runs an audit (default skill: `code-audit`).
  - `POST /run` — runs a general SWE / bug-fix task (default skill: `bug-fix`).
- **🐍 Python Client & CLI:** Includes `clients/python/guardian_client.py` (`GuardianClient.trigger_audit()`) and `scripts/audit_cli.py`.
- **✅ Verified with Pytest (`tests/test_agent.py`):** Covers invalid workspace handling, path traversal blocking, destructive command rejection, and FastAPI route registration.

---

## 🏗️ Architecture

```mermaid
flowchart LR
    C["GuardianClient / curl / CLI"] --> S["guardian-server (FastAPI)\nGET / · POST /audit · POST /run"]
    S --> A["guardian-sdk (GuardianAgent)\nmax_steps=15 · ToolRegistry · LLMClient"]
    A <--> L["OpenRouter Chat Completions API"]
    A --> SK[".agents/skills/\ncode-audit.md · bug-fix.md"]
    A --> W["guardian-workspace\nvalidate_workspace()"]
    A --> T["guardian-tools (Sandboxed)\nlist_files · read_file · edit_file\nrun_terminal · write_audit_report"]
    T --> R["Target Repository + CODE_AUDIT.md"]
```

---

## 📂 Project Structure

```text
repo-guardian-agent/
├── guardian-sdk/                   # Core agent loop, ToolRegistry, LLMClient & skill loader
│   └── guardian_sdk/
│       ├── agent.py                # GuardianAgent & run_repo_guardian()
│       ├── llm.py                  # OpenRouter urllib client with tool_choice="auto"
│       ├── skills.py               # .agents/skills/<name>.md loader
│       └── tools.py                # Auto-schema ToolRegistry
├── guardian-tools/                 # Sandboxed workspace tools & default prompts
│   └── guardian_tools/
│       ├── filesystem.py           # 5 tools + _safe_path() & BLOCKED_COMMANDS
│       └── prompts.py              # DEFAULT_AUDIT_PROMPT
├── guardian-workspace/             # Workspace root validation
│   └── guardian_workspace/
│       └── manager.py              # validate_workspace()
├── guardian-server/                # FastAPI v0.2.0 REST server
│   └── guardian_server/
│       └── app.py                  # GET /, POST /audit, POST /run
├── .agents/skills/                 # Reusable Markdown agent playbooks
│   ├── code-audit.md
│   └── bug-fix.md
├── clients/python/
│   └── guardian_client.py          # Lightweight HTTP client (GuardianClient)
├── scripts/
│   └── audit_cli.py                # One-command CLI runner
├── examples/
│   └── run_audit_demo.py           # Example audit invocation
├── tests/
│   └── test_agent.py               # Guardrail, workspace & API route tests
└── assets/
    ├── repoguardian_demo.gif       # Animated README showcase (autoplay)
    └── repoguardian_demo.webm      # Full-resolution showcase video
```

---

## 🚀 Quick Start

### 1. Clone & Install
```bash
git clone https://github.com/tanisha162/repo-guardian-agent.git
cd repo-guardian-agent
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e ./guardian-sdk -e ./guardian-tools -e ./guardian-workspace -e ./guardian-server
```

### 2. Configure `.env`
```env
OPENROUTER_API_KEY=your_openrouter_api_key
LLM_MODEL=openai/gpt-4o-mini   # optional override
```

### 3. Run via CLI
```bash
python scripts/audit_cli.py /path/to/target/repo
```

### 4. Run as FastAPI Server & Python Client
```bash
uvicorn guardian_server.app:app --reload --port 8000
```
```python
from clients.python.guardian_client import GuardianClient

client = GuardianClient("http://127.0.0.1:8000")
result = client.trigger_audit(workspace="/path/to/target/repo", skill="code-audit")
print(result["summary"])
```

### 5. Run Tests
```bash
pytest tests/test_agent.py
```

---

## 👩‍💻 Author

**Tanisha Gupta** — Computer Science Undergraduate (2027) · AI & LLM Engineering  
- **GitHub:** [@tanisha162](https://github.com/tanisha162)  
- **LinkedIn:** [linkedin.com/in/tanisha-gupta162](https://www.linkedin.com/in/tanisha-gupta162/)  
- **LeetCode:** [leetcode.com/u/tanisha162](https://leetcode.com/u/tanisha162/)  
- **Email:** [gtanisha162@gmail.com](mailto:gtanisha162@gmail.com)
