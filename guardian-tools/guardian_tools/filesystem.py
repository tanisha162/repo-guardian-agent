import os
from guardian_sdk.tools import ToolRegistry

def build_default_tools(workspace_root: str) -> ToolRegistry:
    registry = ToolRegistry()

    def _safe_path(rel_path: str) -> str:
        full = os.path.abspath(os.path.join(workspace_root, rel_path))
        if os.path.commonpath([workspace_root, full]) != workspace_root:
            raise PermissionError("Path traversal blocked outside workspace.")
        return full

    @registry.register
    def list_python_files() -> str:
        """List all Python files in the workspace."""
        py_files = []
        for root, dirs, files in os.walk(workspace_root):
            dirs[:] = [d for d in dirs if d not in {".venv", ".git", "__pycache__"}]
            for f in files:
                if f.endswith(".py"):
                    py_files.append(os.path.relpath(os.path.join(root, f), workspace_root))
        return "\n".join(py_files) or "No Python files found."

    @registry.register
    def read_file(rel_path: str) -> str:
        """Read the contents of a file relative to the workspace root."""
        target = _safe_path(rel_path)
        with open(target, "r", encoding="utf-8") as f:
            return f.read()

    @registry.register
    def write_audit_report(content: str) -> str:
        """Write the final markdown report to CODE_AUDIT.md in the workspace root."""
        target = _safe_path("CODE_AUDIT.md")
        with open(target, "w", encoding="utf-8") as f:
            f.write(content)
        return "CODE_AUDIT.md written successfully."

    return registry
