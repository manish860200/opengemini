class Orchestrator:
    def __init__(self, safety, memory, planner, executor):
        self.safety = safety
        self.memory = memory
        self.planner = planner
        self.executor = executor

    def handle_request(self, user_input: str) -> str:
        context = {"query": user_input}

        context = self.safety.run(context)
        if context.get("blocked"):
            return context["response"]

        context = self.memory.run(context)
        context = self.planner.run(context)
        context = self.executor.run(context)

        response = context["response"]
        self.memory.add_assistant_response(response)

        return response
