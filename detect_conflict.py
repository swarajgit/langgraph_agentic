from State import State
from typing import Dict

def detect_conflicts(state: State) -> Dict:
    """
    Detect conflicts between facts in a list.
    
    Args:
        state: The current state dictionary
        
    Returns:
        Dictionary with updated conflict and trace fields
    """
    conflicts = []
    if state["facts"] and len(state["facts"]) >= 2:
        f1, f2 = state["facts"][:2]
        if "always" in f1.lower() or "not always" in f2.lower():
            conflicts.append({"fact1": f1, "fact2": f2})

    trace = state["trace"].copy()
    if conflicts:
        trace.append({"step": "detect_conflicts", "output": f"Conflicts detected: {conflicts}"})
    
    return {
        "conflict": len(conflicts) > 0,
        "trace": trace
    }
