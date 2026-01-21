from core.orchestrator import Orchestrator
from agents.safety_agent import SafetyAgent
from agents.memory_agent import MemoryAgent
from agents.planner_agent import PlannerAgent
from agents.executor_agent import ExecutorAgent

def main():
    orchestrator = Orchestrator(
        SafetyAgent(),
        MemoryAgent(),
        PlannerAgent(),
        ExecutorAgent()
    )

    print("🚀 OpenGemini CLI (type exit to quit)\n")

    while True:
        query = input("User: ")
        if query.lower() == "exit":
            break
        response = orchestrator.handle_request(query)
        print("OpenGemini:", response, "\n")

if __name__ == "__main__":
    main()
