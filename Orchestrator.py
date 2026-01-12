from agents import sales_agent, policy_agent, final_resolver
from State import State
from langgraph.graph import StateGraph
from typing import Dict

class Orchestrator:
    def __init__(self):
        self.app = self._build_graph()
    
    def _build_graph(self):
        graph = StateGraph(state_schema=State)

        graph.add_node("sales_agent", sales_agent)
        graph.add_node("policy_agent", policy_agent)
        graph.add_node("resolver", final_resolver)

        graph.set_entry_point("sales_agent")
        graph.add_edge("sales_agent", "policy_agent")
        
        # Conditional edge: if conflict, loop back to sales_agent; else go to resolver
        def should_continue_negotiation(state: State) -> str:
            if state["conflict"] and state["negotiation_round"] < 3:
                return "sales_agent"  # Loop back for counter-offer
            else:
                return "resolver"  # End negotiation
        
        graph.add_conditional_edges(
            "policy_agent",
            should_continue_negotiation,
            {
                "sales_agent": "sales_agent",
                "resolver": "resolver"
            }
        )


        return graph.compile()
    
    def run(self, question: str) -> Dict:
        if not question:
            raise ValueError("Question must be provided to run the orchestrator.")

        initial_state: State = {
            "query": question,
            "sales_rec": "",
            "policy_rec": "",
            "conflict": False,
            "trace": [],
            "final_answer": "",
            "negotiation_round": 0,
            "last_rejection_reason": "",
            "negotiation_history": []
        }

        # Invoke the graph with increased recursion limit for negotiation rounds
        result = self.app.invoke(
            initial_state,
            config={"recursion_limit": 10}  # Allow up to 25 negotiation rounds (2 nodes per round)
        )

        return {
            "final_answer": result.get("final_answer", ""),
            "trace": result.get("trace", [])
        }
