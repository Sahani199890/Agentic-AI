from agents import coordinator_agent


if __name__ == "__main__":
    question = (
        "What is the population of France and the population of India? "
        "Add both countries' populations and present the result in tabular format."
    )
    response = coordinator_agent.invoke({"input": question})
    print("\n=== FINAL COORDINATOR OUTPUT ===")
    print(response["output"])
