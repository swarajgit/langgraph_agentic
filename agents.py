from State import State
from typing import Dict
from groq import Groq
import os
import json

API_KEY = os.environ.get('GROQ_API_KEY')
client = Groq(api_key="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")

def sales_agent(state: State) -> Dict:
    """Sales agent makes initial offer or counter-offer"""
    
    # Increment round counter
    round_num = state["negotiation_round"] + 1
    
    # Build context from negotiation history
    history_context = ""
    if state["negotiation_history"]:
        history_context = "\n\nPrevious negotiation rounds:\n"
        for round_data in state["negotiation_history"]:
            history_context += f"- Sales offered: {round_data['offer']}\n"
            history_context += f"  Policy rejected because: {round_data['rejection_reason']}\n"

    SALES_PROMPT = """
    You are a sales agent negotiating a deal. 
    Customer query: {query}
    {history_context}
    
    Your goal: Maximize the discount/benefits. 
    If a previous offer was rejected, provide a DIFFERENT counter-offer with better terms.
    
    Return ONLY valid JSON:
    {{
        "offer": "offer details here",
        "reasoning": "why this offer makes sense"
    }}
    """
    
    prompt = SALES_PROMPT.format(
        query=state['query'],
        history_context=history_context
    )
    
    response = client.chat.completions.create(
        model='llama-3.1-8b-instant',
        messages=[{"role": "system", "content": "You are a sales agent focused on closing deals within compliance"},
                  {"role": "user", "content": prompt}],
        temperature=0.4
    )
    
    resp_data = json.loads(response.choices[0].message.content)
    offer = resp_data.get("offer", "")
    
    trace_entry = {
        "round": round_num,
        "agent": "sales_agent",
        "offer": offer,
        "reasoning": resp_data.get("reasoning", "")
    }
    
    trace = state["trace"].copy()
    trace.append(trace_entry)
    
    return {
        "trace": trace,
        "sales_rec": offer,
        "negotiation_round": round_num,
        "conflict": False  # Reset conflict flag for new round
    }
    
    trace_entry = {
        "round": state["negotiation_round"],
        "agent": "sales_agent",
        "offer": offer,
        "reasoning": resp_data.get("reasoning", "")
    }
    
    trace = state["trace"].copy()
    trace.append(trace_entry)
    
    return {
        "trace": trace,
        "sales_rec": offer,
        "conflict": False  # Reset conflict flag for new round
    }

def policy_agent(state: State) -> Dict:
    """Policy agent reviews offer and either accepts or rejects with reason"""
    
    conflict = False
    policy_rec = ""
    rejection_reason = ""
    trace = state["trace"].copy()
    
    # Policy rules
    MAX_DISCOUNT = 20
    ALLOWED_ADDITIONS = ["free shipping", "gift", "warranty"]
    
    # Check discount percentage
    discount_match = None
    if "discount" in state["sales_rec"].lower():
        import re
        numbers = re.findall(r'\d+', state["sales_rec"])
        if numbers:
            discount_amount = int(numbers[0])
            if discount_amount > MAX_DISCOUNT:
                conflict = True
                rejection_reason = f"Discount {discount_amount}% exceeds max policy of {MAX_DISCOUNT}%"
                policy_rec = f"Reject: {rejection_reason}"
    
    if conflict:
        trace_entry = {
            "round": state["negotiation_round"],
            "agent": "policy_agent",
            "decision": "REJECTED",
            "reason": rejection_reason
        }
        trace.append(trace_entry)
        
        # Add to negotiation history for sales agent to learn from
        negotiation_history = state.get("negotiation_history", []).copy()
        negotiation_history.append({
            "round": state["negotiation_round"],
            "offer": state["sales_rec"],
            "rejection_reason": rejection_reason
        })
    else:
        trace_entry = {
            "round": state["negotiation_round"],
            "agent": "policy_agent",
            "decision": "APPROVED",
            "reason": "Within policy limits"
        }
        trace.append(trace_entry)
        policy_rec = "Approved"
        negotiation_history = state.get("negotiation_history", [])
    
    return {
        "trace": trace,
        "policy_rec": policy_rec,
        "conflict": conflict,
        "last_rejection_reason": rejection_reason,
        "negotiation_history": negotiation_history
    }

def final_resolver(state: State) -> Dict:
    """Resolver provides final decision or ends negotiation"""
    
    final_answer = ""
    trace = state["trace"].copy()
    
    MAX_ROUNDS = 3  # Prevent infinite loops
    
    if state["conflict"] and state["negotiation_round"] < MAX_ROUNDS:
        # Negotiation continues - don't finalize yet
        return {
            "trace": trace,
            "conflict": state["conflict"],  # Keep conflict flag true to trigger next round
            "final_answer": "",  # Empty final answer means negotiation continues
            "should_continue": True
        }
    elif state["conflict"] and state["negotiation_round"] >= MAX_ROUNDS:
        # Max rounds reached
        final_answer = "Negotiation failed: Could not find acceptable terms within policy."
        trace.append({
            "step": "resolver",
            "output": "Max negotiation rounds reached. No agreement."
        })
    else:
        # Conflict resolved - offer accepted
        final_answer = f"Deal approved: {state['sales_rec']}"
        trace.append({
            "step": "resolver",
            "output": "Offer accepted and approved."
        })
    
    return {
        "trace": trace,
        "final_answer": final_answer,
        "conflict": state["conflict"]
    }
        







