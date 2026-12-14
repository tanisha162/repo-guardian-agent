import os
import sys
from repo_guardian import run_repo_guardian

if __name__ == "__main__":
    workspace = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
    run_repo_guardian(workspace)
