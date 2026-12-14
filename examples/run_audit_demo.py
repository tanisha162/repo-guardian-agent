import os
from repo_guardian import run_repo_guardian

if __name__ == "__main__":
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    run_repo_guardian(repo_root)
