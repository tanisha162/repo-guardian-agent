import os
def validate_workspace(path: str) -> str:
    abs_path = os.path.abspath(path)
    if not os.path.isdir(abs_path):
        raise FileNotFoundError(f"Workspace not found: {abs_path}")
    return abs_path
