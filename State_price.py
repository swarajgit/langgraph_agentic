from typing import TypedDict, List, Any

class State(TypedDict):
    query: str
    sales_rec: str
    policy_rec: str
    trace: List[dict]
    conflict: bool
    final_answer: str
    negotiation_round: int
    last_rejection_reason: str
    negotiation_history: List[dict]  # Track all offers and rejections
