import os
from guardian_sdk import run_repo_guardian
if __name__ == "__main__":
    run_repo_guardian(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
