"""
=============================================================================
LANGCHAIN PRACTICE - PURE TODO CANVAS
=============================================================================

TODO LIST:
1. Import your choice of LLM:
   - Free Google Gemini: from langchain_google_genai import ChatGoogleGenerativeAI
   - Free Groq (Llama-3): from langchain_groq import ChatGroq
   - Free Local Ollama: from langchain_community.chat_models import ChatOllama
   - OpenAI (optional): from langchain_openai import ChatOpenAI

2. Initialize your LLM with your chosen parameters (e.g. temperature=0).

3. Import the booking tools from langchain.tools_adapter:
   from langchain.tools_adapter import BOOKING_TOOLS
   (Available tools: search_movies, get_movie_details, find_showtimes,
    check_seat_availability, book_movie_tickets, cancel_ticket_booking)

4. Bind the tools to your LLM:
   llm_with_tools = llm.bind_tools(BOOKING_TOOLS)

5. Create your system message / instructions and human message:
   - SystemMessage(content="You are ShowPulse, an AI assistant for BookMyShow...")
   - HumanMessage(content=user_query)

6. Invoke your model with the messages list.

7. Check if the model made tool calls (ai_message.tool_calls):
   - If YES: execute the tool with the provided arguments and append ToolMessage.
   - If NO: you have your final answer.

8. Return the final text string response.
=============================================================================
"""

def run_custom_langchain_agent(user_query: str) -> str:
    # Write your LangChain agent implementation here following the TODO list above.
    pass

if __name__ == "__main__":
    test_query = "What movies are showing in Mumbai?"
    print(f"Testing LangChain Agent with: '{test_query}'")
    result = run_custom_langchain_agent(test_query)
    print("Result:", result)
