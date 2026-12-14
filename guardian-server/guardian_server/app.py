from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from guardian_sdk import run_repo_guardian

app = FastAPI(
    title="RepoGuardian SWE Agent Server",
    description="General-purpose autonomous software engineering & code audit agent server",
    version="0.2.0",
)

class AgentTaskRequest(BaseModel):
    workspace: str
    task: str | None = None
    skill: str | None = "code-audit"

@app.get("/")
def health_check():
    return {"service": "RepoGuardian SWE Agent SDK", "status": "running", "endpoints": ["POST /audit", "POST /run"]}

@app.post("/audit")
def trigger_audit(req: AgentTaskRequest):
    try:
        output = run_repo_guardian(req.workspace, req.task, skill=req.skill)
        return {"status": "completed", "workspace": req.workspace, "summary": output}
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/run")
def run_swe_task(req: AgentTaskRequest):
    try:
        output = run_repo_guardian(req.workspace, req.task, skill=req.skill or "bug-fix")
        return {"status": "completed", "workspace": req.workspace, "summary": output}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
