"""
=============================================================================
LANGGRAPH PRACTICE - PURE TODO CANVAS
=============================================================================

TODO LIST:
1. Define your State schema:
   - Use TypedDict with `messages: Annotated[list, add_messages]`

2. Initialize your LLM and bind the tools:
   - from langchain.tools_adapter import BOOKING_TOOLS
   - model_with_tools = llm.bind_tools(BOOKING_TOOLS)

3. Define the 'agent' node:
   - A function that takes current state, calls model_with_tools, and returns updated messages.

4. Define the 'tools' node:
   - Use LangGraph's prebuilt ToolNode(BOOKING_TOOLS).

5. Define the conditional edge function 'should_continue':
   - Inspect state["messages"][-1]
   - If it has tool_calls -> return "tools"
   - Otherwise -> return END

6. Assemble the StateGraph:
   - workflow = StateGraph(YourState)
   - workflow.add_node("agent", agent_node)
   - workflow.add_node("tools", tools_node)
   - workflow.add_edge(START, "agent")
   - workflow.add_conditional_edges("agent", should_continue, ["tools", END])
   - workflow.add_edge("tools", "agent")

7. Compile the graph with a memory checkpointer:
   - app = workflow.compile(checkpointer=MemorySaver())

8. In run_custom_langgraph_agent(user_query):
   - Invoke your compiled graph with HumanMessage(content=user_query)
   - Return the final message content string.
=============================================================================
"""

def run_custom_langgraph_agent(user_query: str) -> str:
    # Write your LangGraph implementation here following the TODO list above.
    pass

if __name__ == "__main__":
    test_query = "What shows are available today?"
    print(f"Testing LangGraph Agent with: '{test_query}'")
    result = run_custom_langgraph_agent(test_query)
    print("Result:", result)
