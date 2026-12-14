import pytest
from repo_guardian.agent import run_repo_guardian

def test_missing_workspace_raises(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "test-key")
    with pytest.raises(FileNotFoundError):
        run_repo_guardian("non_existent_directory_xyz")
