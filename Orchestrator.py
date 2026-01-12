from research_agent import research_agent
from detect_conflict import detect_conflicts
from resolver import resolver
from State import State
from writer_agent import writer_agent
from langgraph.graph import StateGraph
from typing import Dict

class Orchestrator:
    def __init__(self):
        self.app = self._build_graph()
    
    def _build_graph(self):
        graph = StateGraph(state_schema=State)

        graph.add_node("research_agent", research_agent)
        graph.add_node("detect_conflicts", detect_conflicts)
        graph.add_node("resolver", resolver)
        graph.add_node("writer_agent", writer_agent)

        graph.set_entry_point("research_agent")
        graph.add_edge("research_agent", "detect_conflicts")
        graph.add_edge("detect_conflicts", "resolver")
        graph.add_edge("resolver", "writer_agent")

        return graph.compile()

    def run(self, question: str) -> Dict:
        if not question:
            raise ValueError("Question must be provided to run the orchestrator.")

        initial_state: State = {
            "question": question,
            "facts": [],
            "conflict": False,
            "choosen_fact": None,
            "trace": [],
            "answer": ""
        }

        result = self.app.invoke(initial_state)

        return {
            "final_answer": result["answer"],
            "trace": result["trace"]
        }

