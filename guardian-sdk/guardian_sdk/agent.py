import os
from dotenv import load_dotenv
from .llm import LLMClient
from .tools import ToolRegistry
from guardian_tools.filesystem import build_default_tools
from guardian_tools.prompts import DEFAULT_AUDIT_PROMPT
from guardian_workspace.manager import validate_workspace

load_dotenv()

class GuardianAgent:
    def __init__(self, llm: LLMClient, registry: ToolRegistry, max_steps: int = 12):
        self.llm = llm
        self.registry = registry
        self.max_steps = max_steps

    def run(self, task: str) -> str:
        messages = [
            {"role": "system", "content": "You are RepoGuardian, an autonomous code auditing engine. Use tools to inspect files and write CODE_AUDIT.md."},
            {"role": "user", "content": task},
        ]
        for step in range(1, self.max_steps + 1):
            reply = self.llm.chat(messages, tools=self.registry.schemas)
            messages.append(reply)
            tool_calls = reply.get("tool_calls")
            if not tool_calls:
                return reply.get("content", "Audit completed.")
            for tc in tool_calls:
                fn_name = tc["function"]["name"]
                fn_args = tc["function"]["arguments"]
                print(f"[Step {step}] Executing tool: {fn_name}")
                obs = self.registry.execute(fn_name, fn_args)
                messages.append({"role": "tool", "tool_call_id": tc["id"], "content": obs})
        return "Max steps reached."

def run_repo_guardian(target_workspace: str, custom_task: str | None = None) -> str:
    api_key = os.getenv("OPENROUTER_API_KEY")
    model_name = os.getenv("LLM_MODEL", "openai/gpt-4o-mini")
    if not api_key:
        raise ValueError("Set OPENROUTER_API_KEY in .env")
    workspace = validate_workspace(target_workspace)
    registry = build_default_tools(workspace)
    llm = LLMClient(model=model_name, api_key=api_key)
    agent = GuardianAgent(llm=llm, registry=registry)
    result = agent.run(custom_task or DEFAULT_AUDIT_PROMPT)
    print(f"\n[Completed] {result}")
    return result
