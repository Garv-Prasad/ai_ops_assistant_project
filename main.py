from fastapi import FastAPI
from pydantic import BaseModel
from agents.planner import plan_task
from agents.executor import execute_plan
from agents.verifier import verify_output

app = FastAPI(title="AI Operations Assistant")

class Task(BaseModel):
    query: str

@app.post("/run")
def run_task(task: Task):
    plan = plan_task(task.query)
    executed = execute_plan(plan)
    verified = verify_output(executed)

    return {
        "plan": plan,
        "final_output": verified
    }
