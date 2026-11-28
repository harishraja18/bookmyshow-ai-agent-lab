"""
CLI script to interactively test your LangChain agent.
Run with: python langchain/test_agent.py
"""
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from langchain.agent_starter import run_custom_langchain_agent
from langchain.example_solution import run_example_langchain_agent

def main():
    print("=" * 60)
    print("🎬 BookMyShow - LangChain Agent CLI Tester")
    print("=" * 60)
    print("Type your questions below (or 'exit' to quit).\n")

    while True:
        try:
            user_input = input("\nYou: ").strip()
            if not user_input:
                continue
            if user_input.lower() in ["exit", "quit", "q"]:
                print("Goodbye!")
                break

            print("\nAgent Thinking...")
            try:
                # Try user's custom agent first
                response = run_custom_langchain_agent(user_input)
                print(f"\n[Custom Agent]:\n{response}")
            except NotImplementedError:
                # Fallback to example solution so user can see it in action
                print("(Note: Running example_solution.py since agent_starter.py has TODOs)")
                response = run_example_langchain_agent(user_input)
                print(f"\n[Example Agent]:\n{response}")

        except KeyboardInterrupt:
            print("\nExiting.")
            break

if __name__ == "__main__":
    main()
