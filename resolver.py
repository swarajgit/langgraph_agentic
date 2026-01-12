from State import State
from typing import Dict

def resolver(state: State) -> Dict:
    """
    Resolve conflicts by scoring facts and selecting the best one.
    
    Args:
        state: The current state dictionary
        
    Returns:
        Dictionary with updated choosen_fact and trace fields
    """
    trace = state["trace"].copy()
    
    if not state["conflict"]:
        trace.append({"step": "resolver", "output": "No conflicts to resolve."})
        return {
            "choosen_fact": None,
            "trace": trace
        }
    
    def score(fact: str) -> float:
        # Simple scoring: longer facts get higher scores
        score = 0.0
        if "always" in fact or "recommend" in fact:
            score += 1.0
        if "specific" in fact or "sometimes" in fact:
            score += 0.5
        return score

    facts = state["facts"]
    if not facts:
        return {
            "choosen_fact": None,
            "trace": trace
        }
    
    scored = [(fact, score(fact)) for fact in facts]
    choosen_fact = max(scored, key=lambda x: x[1])[0]
    trace.append({"step": "resolver", "scores": dict(scored), "choosen_fact": choosen_fact})

    return {
        "choosen_fact": choosen_fact,
        "trace": trace
    }