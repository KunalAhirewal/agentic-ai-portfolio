from agent import run_agent


if __name__ == "__main__":
    print('=== Simple Agentic AI Demo ===')
    goal = input("Enter your goal: ")
    result = run_agent(goal)
    print("\n=== Final Result ===")
    print(result)