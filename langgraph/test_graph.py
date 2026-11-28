"""
CLI script to interactively test your LangGraph agent with multi-turn conversation memory.
Run with: python langgraph/test_graph.py
"""
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from langgraph.graph_starter import run_custom_langgraph_agent
from langgraph.example_solution import run_example_langgraph_agent

def main():
    print("=" * 60)
    print("📊 BookMyShow - LangGraph Agent CLI Tester (With Thread Memory)")
    print("=" * 60)
    print("Type your questions below (or 'exit' to quit).\n")

    thread_id = "cli_session_1"

    while True:
        try:
            user_input = input("\nYou: ").strip()
            if not user_input:
                continue
            if user_input.lower() in ["exit", "quit", "q"]:
                print("Goodbye!")
                break

            print("\nGraph executing nodes...")
            try:
                response = run_custom_langgraph_agent(user_input)
                print(f"\n[Custom LangGraph]:\n{response}")
            except NotImplementedError:
                print("(Note: Running example_solution.py since graph_starter.py has TODOs)")
                response = run_example_langgraph_agent(user_input, thread_id=thread_id)
                print(f"\n[Example LangGraph]:\n{response}")

        except KeyboardInterrupt:
            print("\nExiting.")
            break

if __name__ == "__main__":
    main()
