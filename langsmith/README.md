# LangSmith Practice Lab: Tracing, Observability & Free Evals

Welcome to the LangSmith learning workspace!

LangSmith gives you full X-ray vision into what your LangChain, LangGraph, and DeepAgents are doing behind the scenes:
- Exact tool inputs and outputs
- LLM reasoning steps and prompt templates
- Token usage and latency per node
- Error debugging and regression testing

---

## 💰 Using LangSmith for 100% Free
LangSmith has a generous **Free Developer Tier**:
- **5,000 traces per month free forever**
- Zero credit card required!

### Setup (3 Steps):
1. Sign up at **[smith.langchain.com](https://smith.langchain.com/)**
2. Generate an API Key under **Settings > API Keys**
3. Add these lines to your `.env` file:
```bash
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY="lsv2_pt_your_free_key_here..."
LANGCHAIN_PROJECT="bookmyshow-agent"
```

Once those 3 environment variables are set, **ANY** LangChain or LangGraph code you run automatically streams traces to your LangSmith dashboard!

---

## 📁 Files in This Directory
- **`setup_tracer.py`**: Verifies that your LangSmith API key and tracing configuration are working properly.
- **`eval_dataset.py`**: Contains benchmark evaluation test cases (movie search, showtime retrieval, seat checking, booking flow) to grade your agent's accuracy.

---

## 🚀 How to Test Tracing
```bash
python langsmith/setup_tracer.py
```
Then visit your dashboard at `https://smith.langchain.com` and open the `bookmyshow-agent` project!
