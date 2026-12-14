from fastapi import FastAPI
from pydantic import BaseModel
from guardian_sdk import run_repo_guardian

app = FastAPI(title="RepoGuardian Agent Server")

class AuditRequest(BaseModel):
    workspace: str
    task: str | None = None

@app.post("/audit")
def trigger_audit(req: AuditRequest):
    run_repo_guardian(req.workspace, req.task)
    return {"status": "completed", "workspace": req.workspace}
