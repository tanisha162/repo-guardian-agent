import os
import subprocess
from guardian_sdk.tools import ToolRegistry

BLOCKED_COMMANDS = ("rm -rf", "del /s", "format ", "shutdown", "mkfs", "rmdir /s")

def build_default_tools(workspace_root: str) -> ToolRegistry:
    registry = ToolRegistry()

    def _safe_path(rel_path: str) -> str:
        full = os.path.abspath(os.path.join(workspace_root, rel_path))
        if os.path.commonpath([workspace_root, full]) != workspace_root:
            raise PermissionError("Path traversal blocked outside workspace.")
        return full

    @registry.register
    def list_files(subdir: str = ".") -> str:
        """List files in the workspace or a specific subdirectory."""
        base = _safe_path(subdir)
        items = []
        for root, dirs, files in os.walk(base):
            dirs[:] = [d for d in dirs if d not in {".venv", ".git", "__pycache__", "node_modules"}]
            for f in files:
                items.append(os.path.relpath(os.path.join(root, f), workspace_root))
        return "\n".join(items) or "No files found."

    @registry.register
    def read_file(rel_path: str) -> str:
        """Read the contents of a file relative to the workspace root."""
        target = _safe_path(rel_path)
        with open(target, "r", encoding="utf-8") as f:
            return f.read()

    @registry.register
    def edit_file(rel_path: str, content: str) -> str:
        """Create or overwrite a file inside the workspace with updated content."""
        target = _safe_path(rel_path)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Updated {rel_path} successfully."

    @registry.register
    def run_terminal(command: str) -> str:
        """Run a safe shell command (e.g., pytest, git status, python) inside the workspace."""
        lowered = command.lower().strip()
        if any(bad in lowered for bad in BLOCKED_COMMANDS):
            return "Blocked: Destructive command rejected by sandbox guardrail."
        proc = subprocess.run(
            command,
            shell=True,
            cwd=workspace_root,
            capture_output=True,
            text=True,
            timeout=30,
        )
        out = (proc.stdout + "\n" + proc.stderr).strip()
        return f"Exit code: {proc.returncode}\n{out[:3000]}"

    @registry.register
    def write_audit_report(content: str) -> str:
        """Write a structured markdown report to CODE_AUDIT.md in the workspace root."""
        target = _safe_path("CODE_AUDIT.md")
        with open(target, "w", encoding="utf-8") as f:
            f.write(content)
        return "CODE_AUDIT.md written successfully."

    return registry
