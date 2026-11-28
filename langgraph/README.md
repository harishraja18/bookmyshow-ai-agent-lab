# LangGraph Practice Lab: State Machines & Tool Routing

Welcome to your LangGraph learning workspace! In this folder, you will practice modeling agentic workflows as state graphs with conditional routing and memory.

---

## 🎯 Core Concepts You Will Practice
1. **Agent State (`TypedDict`)**: Defining what data flows through your nodes (messages, user state, booking draft).
2. **Nodes**: Python functions that receive current state and return state updates (e.g. `agent_node`, `tools_node`).
3. **Edges & Conditional Edges**: Deciding the next step dynamically (e.g., if model called a tool $\to$ route to `tools`, else $\to$ route to `END`).
4. **Memory & Checkpointing**: Persisting conversational thread state using `MemorySaver`.
5. **Human-in-the-Loop**: Adding a confirmation interrupt before executing ticket bookings!

---

## 📁 Files in This Directory
- **`graph_starter.py`**: **Your main practice file!** Contains step-by-step `TODO` comments to assemble your graph.
- **`state.py`**: Pre-defined state schemas (`BookingState`) ready for you to use.
- **`test_graph.py`**: Interactive CLI script to test your state graph in the terminal.
- **`example_solution.py`**: Fully working reference implementation of a LangGraph agent.

---

## 🚀 How to Run Your Graph
```bash
python langgraph/test_graph.py
```
Or use the **AI Copilot** in the BookMyShow web interface and select the **LangGraph** tab!
