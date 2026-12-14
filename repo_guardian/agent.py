import os
from dotenv import load_dotenv
from openhands.sdk import LLM, Agent, Conversation, Tool
from openhands.tools.file_editor import FileEditorTool
from openhands.tools.task_tracker import TaskTrackerTool
from .prompts import DEFAULT_AUDIT_PROMPT

load_dotenv()

def run_repo_guardian(target_workspace: str, custom_task: str | None = None):
    api_key = os.getenv("OPENROUTER_API_KEY") or os.getenv("GEMINI_API_KEY")
    model_name = os.getenv("LLM_MODEL", "openrouter/deepseek/deepseek-r1")

    if not api_key:
        raise ValueError("Set OPENROUTER_API_KEY or GEMINI_API_KEY in your .env file.")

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

    conversation = Conversation(agent=agent, workspace=target_workspace)
    conversation.send_message(custom_task or DEFAULT_AUDIT_PROMPT)
    conversation.run()
    print(f"\n[Completed] Audit report generated in: {target_workspace}")
