import os, sys
from guardian_sdk import run_repo_guardian
if __name__ == "__main__":
    run_repo_guardian(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
