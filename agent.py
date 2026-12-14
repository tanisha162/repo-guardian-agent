import os
import sys
from dotenv import load_dotenv
from openhands.sdk import LLM, Agent, Conversation, Tool
from openhands.tools.file_editor import FileEditorTool
from openhands.tools.task_tracker import TaskTrackerTool

load_dotenv()

def run_repo_guardian(target_workspace: str, custom_task: str | None = None):
    api_key = os.getenv("OPENROUTER_API_KEY") or os.getenv("GEMINI_API_KEY")
    model_name = os.getenv("LLM_MODEL", "openrouter/deepseek/deepseek-r1")

    if not api_key or "apni_actual" in api_key or "YOUR_NEW" in api_key:
        raise ValueError("Valid OPENROUTER_API_KEY ya GEMINI_API_KEY .env file mein set karein.")

    if not os.path.isdir(target_workspace):
        raise FileNotFoundError(f"Target workspace not found: {target_workspace}")

    llm = LLM(model=model_name, api_key=api_key)

    agent = Agent(
        llm=llm,
        tools=[
            Tool(name=FileEditorTool.name),
            Tool(name=TaskTrackerTool.name),
        ],
    )

    task_prompt = custom_task or (
        "Analyze all Python files in this workspace. "
        "1) Identify potential bugs, missing error handling, hardcoded secrets, or schema validation gaps. "
        "2) Generate a structured CODE_AUDIT.md file with severity levels, file/line references, and concrete fixes. "
        "Do not modify existing source code files."
    )

    conversation = Conversation(agent=agent, workspace=target_workspace)
    conversation.send_message(task_prompt)
    conversation.run()
    print(f"\n[Completed] Audit report generated in: {target_workspace}")

if __name__ == "__main__":
    workspace = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
    run_repo_guardian(workspace)
