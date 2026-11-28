# 🎬 ShowPulse: BookMyShow & AI Agent Practice Lab

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

> A hands-on, 100% zero-cost local project designed for you to practice and master **LangChain**, **LangGraph**, **LangSmith**, and **DeepAgents** with a real BookMyShow ticketing application.

This repository gives you a complete, working backend and modern UI so that **you can write all your agent logic yourself** without getting bogged down by frontend or database boilerplate.

---

## 🚀 Running Locally (with uv)

All dependencies and virtual environments are isolated inside `.venv/` so your macOS system Python stays completely clean.

### Option A: Direct with uv (Recommended)
```bash
uv run app.py
```

### Option B: Activate the .venv
```bash
source .venv/bin/activate
python app.py
```

Open your browser at:
👉 **`http://127.0.0.1:8000`**

---

## 🔑 Environment Configuration (`.env`)
All configuration and keys stay inside `.env` (which is git-ignored and never committed):
```bash
# In your .env file:
GOOGLE_API_KEY=""        # Free Gemini API key
GROQ_API_KEY=""          # Free Groq Llama-3 key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=""     # Free LangSmith tracing key
LANGCHAIN_PROJECT="bookmyshow-agent"
```

---

## 🗂️ Project Structure

```
├── app.py                    # ⚡ One-command runner: python app.py
├── backend/                  # Real BookMyShow business logic & database
│   ├── models.py             # Pydantic schemas (Movie, Show, Theater, Seat, Booking)
│   ├── database.py           # SQLite database with movies, theaters, and seat matrices
│   ├── services.py           # Pure Python functions (search, check seats, book tickets)
│   ├── tools.py              # Ready-to-bind Python tools with type hints & docstrings
│   └── api.py                # FastAPI server & live agent chat gateway
│
├── frontend/                 # Clean, zero-build modern web UI
│   └── index.html            # Browse movies, interactive seat matrix, and AI Copilot drawer
│
├── langchain/                # 📘 YOUR LANGCHAIN PRACTICE LAB
│   ├── README.md             # Tutorial & concepts
│   ├── tools_adapter.py      # Backend tools decorated with @tool
│   ├── agent_starter.py      # 🎯 PURE TODO CANVAS: Write your LangChain agent here!
│   ├── test_agent.py         # Terminal CLI tester (python langchain/test_agent.py)
│   └── example_solution.py   # Reference solution if you need hints
│
├── langgraph/                # 📊 YOUR LANGGRAPH PRACTICE LAB
│   ├── README.md             # StateGraph, Nodes, and Conditional Routing tutorial
│   ├── state.py              # TypedDict AgentState schema
│   ├── graph_starter.py      # 🎯 PURE TODO CANVAS: Build your state machine graph here!
│   ├── test_graph.py         # Terminal CLI tester with conversation memory
│   └── example_solution.py   # Reference solution
│
├── langsmith/                # 🔍 YOUR LANGSMITH OBSERVABILITY LAB
│   ├── README.md             # Free-tier setup guide (zero cost, 5k traces/mo free)
│   ├── setup_tracer.py       # Connection verifier
│   └── eval_dataset.py       # Benchmark evaluation dataset with 5 test cases
│
├── deepagents/               # 🧠 YOUR DEEPAGENTS (MULTI-AGENT) LAB
│   ├── README.md             # Supervisor + Specialist architecture guide
│   ├── deepagent_starter.py  # 🎯 PURE TODO CANVAS: Build Supervisor, Movie Scout & Booking Officer
│   ├── test_deepagent.py     # Terminal CLI tester
│   └── example_solution.py   # Reference multi-agent solution
│
├── requirements.txt          # Python dependencies
├── .env.example              # Free LLM & LangSmith configuration template
└── .gitignore                # Ready for GitHub
```
│   └── eval_dataset.py       # Benchmark evaluation dataset with 5 test cases
│
├── deepagents/               # 🧠 YOUR DEEPAGENTS (MULTI-AGENT) LAB
│   ├── README.md             # Supervisor + Specialist architecture guide
│   ├── deepagent_starter.py  # 🎯 YOUR CANVAS: Build Supervisor, Movie Scout & Booking Officer
│   ├── test_deepagent.py     # Terminal CLI tester
│   └── example_solution.py   # Reference multi-agent solution
│
├── run.py                    # One-command server runner (`python run.py`)
├── requirements.txt          # Python dependencies
├── .env.example              # Free LLM & LangSmith configuration template
└── .gitignore                # Ready for GitHub
```

---

## 🚀 Quick Start (Zero Cost Setup)

### 1. Clone & Set Up Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure Your Free API Keys
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```
Choose any **free** LLM provider (or both):
- **Google Gemini (Free tier)**: Get free key at [Google AI Studio](https://aistudio.google.com/app/apikey) $\to$ set `GOOGLE_API_KEY`
- **Groq (Free tier - Llama 3)**: Get free key at [Groq Console](https://console.groq.com/keys) $\to$ set `GROQ_API_KEY`
- **LangSmith (Free tier)**: Get free key at [smith.langchain.com](https://smith.langchain.com/) $\to$ set `LANGCHAIN_API_KEY`

### 3. Start the Application
```bash
python run.py
```
Open **`http://127.0.0.1:8000`** in your browser!

---

## 🏋️‍♂️ How to Practice

### 1. LangChain (`langchain/agent_starter.py`)
Open `langchain/agent_starter.py`. Follow the numbered `TODO` steps:
1. Select your LLM in `get_llm()`
2. Bind `BOOKING_TOOLS` from `tools_adapter.py`
3. Implement the tool-calling loop in `run_custom_langchain_agent()`
4. Test in terminal:
   ```bash
   python langchain/test_agent.py
   ```
5. Test in browser by opening the **AI Agent Copilot** drawer and selecting **LangChain**!

### 2. LangGraph (`langgraph/graph_starter.py`)
Open `langgraph/graph_starter.py`:
1. Define the `agent_node` that invokes model with conversation state
2. Define the conditional routing edge `should_continue` (checks for `tool_calls`)
3. Wire the `StateGraph`, connect nodes to `ToolNode(BOOKING_TOOLS)`
4. Compile with `MemorySaver()`
5. Test in terminal:
   ```bash
   python langgraph/test_graph.py
   ```

### 3. LangSmith (`langsmith/`)
1. Run `python langsmith/setup_tracer.py` to confirm your connection.
2. Open your [LangSmith Dashboard](https://smith.langchain.com) to inspect every run, latency, token count, and tool arguments!
3. Run `python langsmith/eval_dataset.py` to evaluate your agent's accuracy against benchmark queries.

### 4. DeepAgents (`deepagents/deepagent_starter.py`)
Open `deepagents/deepagent_starter.py`:
1. Build a **Movie Scout** specialist for movie queries and recommendations.
2. Build a **Booking Officer** specialist for showtimes, seat checking, and booking.
3. Build a **Supervisor** router that directs user messages to the right specialist.
4. Test in terminal:
   ```bash
   python deepagents/test_deepagent.py
   ```

---

## 📦 Pushing to GitHub
This repo is already configured with `.gitignore` to prevent committing secrets or database files:
```bash
git init
git add .
git commit -m "Initial commit: BookMyShow AI Agent Playground for LangChain, LangGraph, LangSmith, and DeepAgents"
git branch -M main
git remote add origin <your-github-repo-url>
git push -u origin main
```
