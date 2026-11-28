"""
REFERENCE IMPLEMENTATION: LangGraph Tool-Calling StateGraph.
"""
import os
import sys
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

SYSTEM_MESSAGE = SystemMessage(content=(
    "You are ShowPulse, an AI booking copilot for BookMyShow built with LangGraph. "
    "You have access to tools for querying movies, theaters, seat layouts, and booking tickets."
))

def build_reference_graph():
    llm = get_fallback_or_mock_llm()
    if not llm:
        return None

    model_with_tools = llm.bind_tools(BOOKING_TOOLS)

    def agent_node(state: BookingState):
        messages = [SYSTEM_MESSAGE] + list(state["messages"])
        response = model_with_tools.invoke(messages)
        return {"messages": [response]}

    tools_node = ToolNode(BOOKING_TOOLS)

    def should_continue(state: BookingState):
        last_message = state["messages"][-1]
        if hasattr(last_message, "tool_calls") and len(last_message.tool_calls) > 0:
            return "tools"
        return END

    workflow = StateGraph(BookingState)
    workflow.add_node("agent", agent_node)
    workflow.add_node("tools", tools_node)

    workflow.add_edge(START, "agent")
    workflow.add_conditional_edges("agent", should_continue, ["tools", END])
    workflow.add_edge("tools", "agent")

    checkpointer = MemorySaver()
    return workflow.compile(checkpointer=checkpointer)

_graph_instance = None

def run_example_langgraph_agent(user_query: str, thread_id: str = "default_user") -> str:
    global _graph_instance
    if _graph_instance is None:
        _graph_instance = build_reference_graph()

    if _graph_instance is None:
        from langchain.example_solution import run_example_langchain_agent
        return f"[LangGraph Simulation]:\n{run_example_langchain_agent(user_query)}"

    config = {"configurable": {"thread_id": thread_id}}
    result = _graph_instance.invoke(
        {"messages": [HumanMessage(content=user_query)]},
        config=config
    )
    return result["messages"][-1].content

if __name__ == "__main__":
    print("Testing LangGraph reference implementation...")
    res = run_example_langgraph_agent("What movies are available in Mumbai?")
    print(res)
