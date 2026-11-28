"""
=============================================================================
LANGCHAIN AGENT PRACTICE - STARTER CANVAS
=============================================================================
Write your own LangChain agent here!

Steps to complete:
1. Initialize your LLM (Free options: ChatGoogleGenerativeAI, ChatGroq, or ChatOllama).
2. Bind the tools from `langchain.tools_adapter`.
3. Create a prompt template / system message.
4. Execute the tool-calling loop or use create_tool_calling_agent.
5. Return the final answer in `run_custom_langchain_agent()`.
=============================================================================
"""
import os
import sys
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# =============================================================================
# TODO 1: Choose and Initialize Your LLM
# =============================================================================
def get_llm():
    """
    Configure and return your language model.
    Choose ANY of the free providers below:
    """
    # OPTION A: Google Gemini (Free tier)
    # from langchain_google_genai import ChatGoogleGenerativeAI
    # return ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0)

    # OPTION B: Groq (Free tier - ultra fast Llama 3)
    # from langchain_groq import ChatGroq
    # return ChatGroq(model_name="llama-3.3-70b-versatile", temperature=0)

    # OPTION C: Ollama (100% Free & Local)
    # from langchain_community.chat_models import ChatOllama
    # return ChatOllama(model="llama3", temperature=0)

    # OPTION D: OpenAI (if you have an API key)
    # from langchain_openai import ChatOpenAI
    # return ChatOpenAI(model="gpt-4o-mini", temperature=0)

    raise NotImplementedError(
        "TODO 1: Select an LLM provider in get_llm(). Check the commented options above!"
    )

# =============================================================================
# TODO 2: Create Your Agent System Prompt
# =============================================================================
SYSTEM_PROMPT = """You are ShowPulse, an expert AI booking assistant for BookMyShow.
Help users find movies, check showtimes in their city, inspect available seats,
and book or cancel tickets using your tools.
Always confirm seat numbers and show details before booking!
"""

# =============================================================================
# TODO 3: Implement the Agent Execution Logic
# =============================================================================
def run_custom_langchain_agent(user_query: str) -> str:
    """
    Takes the user's message, runs your LangChain agent, and returns the response.
    
    HINT for modern LangChain:
    1. llm = get_llm()
    2. llm_with_tools = llm.bind_tools(BOOKING_TOOLS)
    3. messages = [SystemMessage(content=SYSTEM_PROMPT), HumanMessage(content=user_query)]
    4. ai_msg = llm_with_tools.invoke(messages)
    5. If ai_msg.tool_calls:
         Execute the tools and send ToolMessages back to the model, or use AgentExecutor!
    """
    # Replace this placeholder with your implementation:
    raise NotImplementedError("TODO 3: Implement run_custom_langchain_agent() with your agent logic!")

if __name__ == "__main__":
    print("Testing custom LangChain agent...")
    query = "What movies are showing in Mumbai?"
    print(f"Query: {query}")
    try:
        response = run_custom_langchain_agent(query)
        print("Response:\n", response)
    except NotImplementedError as e:
        print("\nReady for you to build! 👇")
        print(e)
