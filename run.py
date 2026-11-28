"""
ShowPulse - One-click runner to start the FastAPI server and BookMyShow application.
Run with: python run.py
"""
import uvicorn
import webbrowser
import os

if __name__ == "__main__":
    port = 8000
    host = "127.0.0.1"
    url = f"http://{host}:{port}"
    print("=" * 60)
    print(f"🎬 Starting BookMyShow AI Agent Playground on: {url}")
    print("=" * 60)
    print("• Frontend & UI:           http://127.0.0.1:8000")
    print("• REST API Documentation:  http://127.0.0.1:8000/docs")
    print("• Practice Folders:")
    print("    - langchain/   -> Write your tool-calling agent")
    print("    - langgraph/   -> Write your state graph agent")
    print("    - langsmith/   -> Observability, tracing & free evals")
    print("    - deepagents/  -> Multi-agent supervisor pattern")
    print("=" * 60)

    uvicorn.run("backend.api:app", host=host, port=port, reload=True)
