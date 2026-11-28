# LangChain Practice Lab: BookMyShow AI Agent

Welcome to your LangChain learning workspace! This folder is designed for you to practice building your own tool-calling agents from scratch, without relying on automated AI generators.

## 🎯 What You Will Build
An AI booking assistant that can:
1. Search movies and filter by city/genre.
2. Look up theater showtimes and ticket pricing.
3. Check real-time seat availability for any show.
4. Book tickets on behalf of the user with their name and email.
5. Cancel bookings and check ticket status.

---

## 📁 Files in This Directory
- **`agent_starter.py`**: **Your main practice file!** Contains guided sections with `TODO` comments. You will write your agent here.
- **`tools_adapter.py`**: All backend tools already wrapped with `@tool` decorators, ready to bind to your LLM.
- **`test_agent.py`**: Standalone terminal script. Run `python langchain/test_agent.py` to test your agent interactively.
- **`example_solution.py`**: A fully working reference solution if you want to inspect how it works or check your approach.

---

## 🛠️ Free LLM Options (Zero Cost!)
You don't need paid OpenAI credits to practice. You can use:
1. **Google Gemini (Free tier)**: `pip install langchain-google-genai`, get a free key from Google AI Studio.
2. **Groq (Free tier)**: `pip install langchain-groq`, ultra-fast Llama-3 with generous free tier.
3. **Ollama (100% Local & Free)**: `pip install langchain-community`, runs `llama3` or `mistral` locally on your Mac.

---

## 🚀 How to Run Your Agent in Terminal
```bash
python langchain/test_agent.py
```
Or run the full web app with `python run.py` and open the **AI Copilot** drawer to test in the BookMyShow UI!
