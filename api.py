from fastapi import FastAPI
from pydantic import BaseModel

from core.orchestrator import Orchestrator
from agents.safety_agent import SafetyAgent
from agents.memory_agent import MemoryAgent
from agents.planner_agent import PlannerAgent
from agents.executor_agent import ExecutorAgent

app = FastAPI(title="OpenGemini API")

orchestrator = Orchestrator(
    SafetyAgent(),
    MemoryAgent(),
    PlannerAgent(),
    ExecutorAgent()
)

class Query(BaseModel):
    query: str

@app.post("/chat")
def chat(q: Query):
    return {"response": orchestrator.handle_request(q.query)}
