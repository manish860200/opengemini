from core.agent_base import Agent
from tools.calculator import CalculatorTool
from rag.retriever import Retriever
from models.llm import LLM
from config import LLM_MODEL

class ExecutorAgent(Agent):
    def __init__(self):
        self.calc = CalculatorTool()
        self.retriever = Retriever()
        self.llm = LLM(LLM_MODEL)

    def run(self, context):
        q = context["query"]
        plan = context["plan"]

        if plan == "tool":
            result = self.calc.run(q)
            context["response"] = self.llm.generate(
                f"Explain this result: {result}"
            )

        elif plan == "rag":
            docs = self.retriever.retrieve(q)
            context["response"] = self.llm.generate(
                f"Use only this info:\n{docs}\n\nQuestion:{q}"
            )

        else:
            context["response"] = self.llm.generate(q)

        return context
