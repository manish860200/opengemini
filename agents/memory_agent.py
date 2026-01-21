from core.agent_base import Agent
from memory.store import MemoryStore

class MemoryAgent(Agent):
    def __init__(self):
        self.store = MemoryStore()

    def run(self, context):
        self.store.add_user_message(context["query"])
        context["memory"] = self.store.get_recent()
        return context

    def add_assistant_response(self, response):
        self.store.add_assistant_message(response)
