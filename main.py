from Orchestrator import Orchestrator
if __name__ == "__main__":
    orch = Orchestrator()
    question = "Is finetuning always better than RAG for LLMs?"
    result = orch.run(question)

    print("Final Answer:", result["final_answer"])
    print("Trace:")
    for step in result["trace"]:
        print(step)