import pytest
from guardian_workspace.manager import validate_workspace
from guardian_tools.filesystem import build_default_tools
from guardian_server.app import app

def test_invalid_workspace():
    with pytest.raises(FileNotFoundError):
        validate_workspace("./non_existent_folder_12345")

def test_sandbox_blocks_path_traversal(tmp_path):
    registry = build_default_tools(str(tmp_path))
    res = registry.execute("read_file", {"rel_path": "../outside.txt"})
    assert "Path traversal blocked" in res

def test_terminal_blocks_destructive_command(tmp_path):
    registry = build_default_tools(str(tmp_path))
    res = registry.execute("run_terminal", {"command": "rm -rf /"})
    assert "Blocked" in res

def test_fastapi_routes_registered():
    paths = [r.path for r in app.routes]
    assert "/audit" in paths
    assert "/run" in paths
