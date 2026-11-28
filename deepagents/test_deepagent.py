"""
CLI script to interactively test your DeepAgents multi-agent team.
Run with: python deepagents/test_deepagent.py
"""
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from deepagents.deepagent_starter import run_custom_deep_agent
from deepagents.example_solution import run_example_deep_agent

def main():
    print("=" * 60)
    print("🧠 BookMyShow - DeepAgents Multi-Agent Team CLI Tester")
    print("=" * 60)
    print("Supervisor coordinates Movie Scout & Booking Officer agents.\n")

    while True:
        try:
            user_input = input("\nYou: ").strip()
            if not user_input:
                continue
            if user_input.lower() in ["exit", "quit", "q"]:
                print("Goodbye!")
                break

            print("\nSupervisor coordinating specialists...")
            try:
                response = run_custom_deep_agent(user_input)
                print(f"\n[Custom DeepAgent]:\n{response}")
            except NotImplementedError:
                print("(Note: Running example_solution.py since deepagent_starter.py has TODOs)")
                response = run_example_deep_agent(user_input)
                print(f"\n[Example DeepAgent]:\n{response}")

        except KeyboardInterrupt:
            print("\nExiting.")
            break

if __name__ == "__main__":
    main()
