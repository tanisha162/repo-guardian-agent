import json
import urllib.request

class GuardianClient:
    """Lightweight Python client for interacting with guardian-server."""
    def __init__(self, base_url: str = "http://127.0.0.1:8000"):
        self.base_url = base_url.rstrip("/")

    def trigger_audit(self, workspace: str, task: str | None = None, skill: str | None = "code-audit") -> dict:
        payload = json.dumps({"workspace": workspace, "task": task, "skill": skill}).encode("utf-8")
        req = urllib.request.Request(
            f"{self.base_url}/audit",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=120) as resp:
            return json.loads(resp.read().decode("utf-8"))
