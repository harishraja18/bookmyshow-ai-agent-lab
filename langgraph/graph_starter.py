r"""
=============================================================================
LANGGRAPH PRACTICE - STARTER CANVAS
=============================================================================
Build your LangGraph state graph here!

Architecture:
  [START]
     │
     ▼
 ┌──────────┐
 │  agent   │◄──────────────┐
 └────┬─────┘               │
      │                     │
      ▼ (conditional edge)  │
   Did model call a tool?   │
    /       \               │
  YES        NO             │
  /            \            │
 ▼              ▼           │
┌────────┐    [END]         │
│ tools  │──────────────────┘
└────────┘
=============================================================================
"""
import os
import sys
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from langgraph.state import BookingState
from langchain.tools_adapter import BOOKING_TOOLS

try:
    from langgraph.graph import StateGraph, START, END
    from langgraph.prebuilt import ToolNode
    from langgraph.checkpoint.memory import MemorySaver
except ImportError:
    StateGraph = START = END = ToolNode = MemorySaver = None

# =============================================================================
# TODO 1: Initialize Your Model & Bind Tools
# =============================================================================
def get_model_with_tools():
    """
    Initialize your LLM and bind `BOOKING_TOOLS`.
    Example:
      from langchain_google_genai import ChatGoogleGenerativeAI
      llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0)
      return llm.bind_tools(BOOKING_TOOLS)
    """
    raise NotImplementedError("TODO 1: Configure your model with bind_tools()")

# =============================================================================
# TODO 2: Define Graph Nodes
# =============================================================================
def agent_node(state: BookingState):
    """
    Node that invokes the LLM with the current conversation history in state['messages'].
    Returns: {"messages": [ai_response]}
    """
    raise NotImplementedError("TODO 2: Implement agent_node to call model with state['messages']")

# Tools node can be built using prebuilt ToolNode(BOOKING_TOOLS)
tools_node = ToolNode(BOOKING_TOOLS) if ToolNode else None

# =============================================================================
# TODO 3: Define Conditional Routing Edge
# =============================================================================
def should_continue(state: BookingState):
    """
    Inspects the last message in state['messages'].
    If it contains tool_calls -> return 'tools'
    Otherwise -> return END
    """
    last_message = state["messages"][-1]
    if hasattr(last_message, "tool_calls") and len(last_message.tool_calls) > 0:
        return "tools"
    return END

# =============================================================================
# TODO 4: Assemble & Compile the StateGraph
# =============================================================================
def build_booking_graph():
    """
    Assemble the graph:
    1. workflow = StateGraph(BookingState)
    2. workflow.add_node("agent", agent_node)
    3. workflow.add_node("tools", tools_node)
    4. workflow.add_edge(START, "agent")
    5. workflow.add_conditional_edges("agent", should_continue, ["tools", END])
    6. workflow.add_edge("tools", "agent")
    7. return workflow.compile(checkpointer=MemorySaver())
    """
    raise NotImplementedError("TODO 4: Assemble StateGraph and compile")

def run_custom_langgraph_agent(user_query: str) -> str:
    """Entry point for frontend/CLI testing."""
    raise NotImplementedError("TODO 5: Run your compiled graph with user_query!")

if __name__ == "__main__":
    print("Testing custom LangGraph agent...")
    try:
        res = run_custom_langgraph_agent("What shows are playing today?")
        print(res)
    except NotImplementedError as e:
        print("\nReady for you to build! 👇")
        print(e)
