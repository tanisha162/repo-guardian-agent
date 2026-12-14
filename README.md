# RepoGuardian AI 🛡️

RepoGuardian AI is an autonomous, AI-driven code auditing agent built using the [OpenHands SDK](https://github.com/All-Hands-AI/OpenHands). It thoroughly inspects repositories for potential bugs, missing error handling, hardcoded secrets, and schema validation gaps, automatically generating a comprehensive and actionable audit report without modifying your source code.

---

## ✨ Features

- **Autonomous Code Auditing**: Automatically analyzes Python files in a target repository using state-of-the-art LLMs.
- **Deep Security & Quality Inspection**: Identifies bugs, unhandled exceptions, exposed API keys/secrets, and input validation gaps.
- **Non-Destructive Analysis**: Inspects code safely and generates a structured `CODE_AUDIT.md` report with severity levels, file/line references, and concrete remediation steps without altering source code.
- **Flexible LLM Integration**: Powered by OpenHands SDK supporting OpenRouter, Google Gemini, and custom model configurations.
- **Task Tracking & File Intelligence**: Leverages OpenHands built-in file editor and task tracker tools for robust context gathering.

---

## 🛠️ Tech Stack

- **Framework**: [OpenHands SDK](https://github.com/All-Hands-AI/OpenHands) (`openhands-sdk`, `openhands-tools`)
- **Language**: Python 3.10+
- **Environment Management**: `python-dotenv`
- **Supported LLMs**: OpenRouter (e.g., DeepSeek-R1), Google Gemini

---

## 🚀 Setup Steps

### 1. Prerequisites
- Python `3.10` or higher installed on your system.
- An API key from [OpenRouter](https://openrouter.ai/) or [Google Gemini](https://aistudio.google.com/).

### 2. Clone and Navigate
```bash
git clone https://github.com/your-username/repo-guardian-agent.git
cd repo-guardian-agent
```

### 3. Create a Virtual Environment
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables
Create a `.env` file in the root directory and add your API keys and preferred model:
```env
OPENROUTER_API_KEY=your_openrouter_api_key_here
# OR
GEMINI_API_KEY=your_gemini_api_key_here

# Optional: Customize LLM model (Defaults to openrouter/deepseek/deepseek-r1)
LLM_MODEL=openrouter/deepseek/deepseek-r1
```

---

## 📖 Usage Instructions

Run RepoGuardian AI against your current working directory or any target repository path.

### Audit Current Directory
```bash
python agent.py
```

### Audit a Specific Repository Path
```bash
python agent.py /path/to/target/repository
```

### What Happens Next?
1. The agent initializes with the configured LLM and OpenHands tools (`FileEditorTool`, `TaskTrackerTool`).
2. It systematically scans workspace files.
3. It generates a detailed markdown report named `CODE_AUDIT.md` directly in the target workspace containing:
   - Executive Summary
   - Severity-rated Findings (Critical, High, Medium, Low)
   - File & Line References
   - Concrete, Actionable Fixes

---

## 🤝 Contributing
Contributions, issues, and feature requests are welcome!

---

## 📄 License
This project is licensed under the MIT License.
