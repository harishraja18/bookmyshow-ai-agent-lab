"""
REFERENCE IMPLEMENTATION: LangChain Tool-Calling Agent.
Use this file as a reference or study material if you get stuck building `agent_starter.py`.
"""
import os
import sys
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

def get_fallback_or_mock_llm():
    """Returns an active LLM based on available environment variables, or a lightweight rule fallback."""
    if os.getenv("GOOGLE_API_KEY"):
        try:
            from langchain_google_genai import ChatGoogleGenerativeAI
            return ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0)
        except ImportError:
            pass

    if os.getenv("GROQ_API_KEY"):
        try:
            from langchain_groq import ChatGroq
            return ChatGroq(model_name="llama-3.3-70b-versatile", temperature=0)
        except ImportError:
            pass

    if os.getenv("OPENAI_API_KEY"):
        try:
            from langchain_openai import ChatOpenAI
            return ChatOpenAI(model="gpt-4o-mini", temperature=0)
        except ImportError:
            pass

    return None

def run_example_langchain_agent(user_query: str) -> str:
    """
    Standard Tool-Calling loop using LangChain's bind_tools.
    """
    llm = get_fallback_or_mock_llm()
    
    # If no API key configured yet, provide helpful mock/simulation response
    if not llm:
        from backend.tools import search_movies, find_showtimes, check_seat_availability
        q = user_query.lower()
        if "movie" in q:
            return "Catalog Movies:\n" + "\n".join([f"• {m['title']} ({m['rating']}★) - {', '.join(m['genre'])}" for m in search_movies()])
        elif "show" in q or "time" in q:
            return "Available Shows:\n" + "\n".join([f"• {s['movie_title']} at {s['theater_name']} ({s['show_time']}) - Format: {s['screen_type']}" for s in find_showtimes()])
        elif "seat" in q:
            return str(check_seat_availability("sh-101"))
        return f"💡 No LLM API key detected in `.env`. To activate live Gemini or Groq agent, add your free key to `.env`! Your query was: '{user_query}'"

    tools_by_name = {t.name: t for t in BOOKING_TOOLS}
    llm_with_tools = llm.bind_tools(BOOKING_TOOLS)

    messages = [
        SystemMessage(content=(
            "You are ShowPulse, an AI assistant for BookMyShow. "
            "Use the provided tools to answer movie inquiries, inspect theaters, check seat availability, and book tickets."
        )),
        HumanMessage(content=user_query)
    ]

    # Iterative tool calling loop (up to 5 steps)
    for _ in range(5):
        ai_msg = llm_with_tools.invoke(messages)
        messages.append(ai_msg)

        if not ai_msg.tool_calls:
            return ai_msg.content

        for tool_call in ai_msg.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            selected_tool = tools_by_name.get(tool_name)
            
            if selected_tool:
                tool_output = selected_tool.invoke(tool_args)
            else:
                tool_output = f"Tool '{tool_name}' not found."

            messages.append(ToolMessage(content=str(tool_output), tool_call_id=tool_call["id"]))

    return ai_msg.content

if __name__ == "__main__":
    print("Running Example Solution...")
    res = run_example_langchain_agent("What movies are currently showing?")
    print(res)
