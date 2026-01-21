from core.agent_base import Agent

class SafetyAgent(Agent):
    def run(self, context):
        query = context["query"].lower()
        blocked = ["hack", "kill", "bomb", "ignore previous"]

        for word in blocked:
            if word in query:
                context["blocked"] = True
                context["response"] = "❌ Unsafe or disallowed request."
                return context

        context["blocked"] = False
        return context
