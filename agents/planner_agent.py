from core.agent_base import Agent

class PlannerAgent(Agent):
    def run(self, context):
        q = context["query"].lower()
        if "calculate" in q:
            context["plan"] = "tool"
        elif "document" in q:
            context["plan"] = "rag"
        else:
            context["plan"] = "llm"
        return context
