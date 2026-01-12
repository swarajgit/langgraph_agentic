from Orchestrator import Orchestrator
if __name__ == "__main__":
    orch = Orchestrator()
    question = "Can we give 30 percent discount on the item"
    result = orch.run(question)

    print("Final Answer:", result["final_answer"])
    print("Trace:")
    for step in result["trace"]:
        print(step)