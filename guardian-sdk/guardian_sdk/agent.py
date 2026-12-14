import os
from dotenv import load_dotenv
from openhands.sdk import LLM, Agent, Conversation, Tool
from openhands.tools.file_editor import FileEditorTool
from openhands.tools.task_tracker import TaskTrackerTool
from guardian_tools.prompts import DEFAULT_AUDIT_PROMPT
from guardian_workspace.manager import validate_workspace

load_dotenv()

def run_repo_guardian(target_workspace: str, custom_task: str | None = None):
    api_key = os.getenv("OPENROUTER_API_KEY") or os.getenv("GEMINI_API_KEY")
    model_name = os.getenv("LLM_MODEL", "openrouter/deepseek/deepseek-r1")
    if not api_key:
        raise ValueError("Set OPENROUTER_API_KEY or GEMINI_API_KEY in .env")
    workspace = validate_workspace(target_workspace)
    llm = LLM(model=model_name, api_key=api_key)
    agent = Agent(llm=llm, tools=[Tool(name=FileEditorTool.name), Tool(name=TaskTrackerTool.name)])
    conv = Conversation(agent=agent, workspace=workspace)
    conv.send_message(custom_task or DEFAULT_AUDIT_PROMPT)
    conv.run()
    print(f"\n[Completed] Audit report generated in: {workspace}")
