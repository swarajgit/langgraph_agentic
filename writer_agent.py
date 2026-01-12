from State import State
from typing import Dict

def writer_agent(state: State) -> Dict:
    """
    Generate a final answer based on the chosen fact.
    
    Args:
        state: The current state dictionary
        
    Returns:
        Dictionary with updated answer and trace fields
    """
    print("Writer Agent received state:", state)
    
    choosen_fact = state.get("choosen_fact", "")
    trace = state["trace"].copy()
    
    if choosen_fact and "tuning" in choosen_fact.lower():
        answer = (
            "Fine-tuning can be more effective than Retrieval-Augmented Generation (RAG) in certain scenarios, "
            "especially when the task requires deep understanding and generation based on specific datasets. "
            "However, RAG offers flexibility by leveraging external knowledge bases, making it suitable for "
            "dynamic information retrieval tasks. The choice between the two depends on the specific use case, "
            "data availability, and performance requirements."
        )
    else:
        answer = (
            "Retrieval-Augmented Generation (RAG) can outperform fine-tuning in scenarios where access to "
            "up-to-date or extensive external knowledge is crucial. RAG allows models to retrieve relevant "
            "information from large datasets, enhancing their ability to generate accurate and contextually "
            "relevant responses. Fine-tuning, while powerful for specific tasks, may not adapt as quickly to "
            "new information compared to RAG."
        )
    
    trace.append({"agent": "writer_agent", "output": answer})
    
    return {
        "answer": answer,
        "trace": trace
    }