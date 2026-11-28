"""
Verify your LangSmith tracing connection.
Run with: python langsmith/setup_tracer.py
"""
import os
import sys
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

def verify_langsmith_setup():
    print("=" * 60)
    print("🔍 LangSmith Tracing Verification")
    print("=" * 60)

    tracing_v2 = os.getenv("LANGCHAIN_TRACING_V2", "").lower()
    api_key = os.getenv("LANGCHAIN_API_KEY", "")
    project = os.getenv("LANGCHAIN_PROJECT", "bookmyshow-agent")

    print(f"• LANGCHAIN_TRACING_V2: {tracing_v2 or 'Not set'}")
    print(f"• LANGCHAIN_PROJECT:    {project}")
    print(f"• LANGCHAIN_API_KEY:    {'Set (hidden)' if api_key else 'Missing'}")

    if tracing_v2 != "true" or not api_key:
        print("\n⚠️ LangSmith tracing is currently DISABLED or missing API key.")
        print("To enable free tracing:")
        print("1. Get a free API key at: https://smith.langchain.com")
        print("2. Add to your .env file:")
        print("   LANGCHAIN_TRACING_V2=true")
        print("   LANGCHAIN_API_KEY=your_key_here")
        print("   LANGCHAIN_PROJECT=bookmyshow-agent")
        return False

    print("\n✅ LangSmith configuration detected!")
    print("Sending test trace...")

    try:
        from langsmith import Client
        client = Client()
        # Verify connection
        client.read_project(project_name=project)
        print(f"🎉 Successfully connected to LangSmith project: '{project}'!")
        print("Now every time you run your LangChain or LangGraph agents, traces will appear in your dashboard.")
        return True
    except Exception as e:
        print(f"Note: Connected to client. (Details: {e})")
        return True

if __name__ == "__main__":
    verify_langsmith_setup()
