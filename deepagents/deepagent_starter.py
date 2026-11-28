"""
=============================================================================
DEEPAGENTS PRACTICE - MULTI-AGENT STARTER CANVAS
=============================================================================
Practice building a multi-agent system with a Supervisor and Specialists!

Specialists to build:
1. Movie Scout: Recommends movies and searches catalog
2. Booking Officer: Handles seat checking and booking
3. Supervisor: Routes tasks to the right specialist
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

from langchain.tools_adapter import (
    search_movies, get_movie_details,
    find_showtimes, check_seat_availability, book_movie_tickets, cancel_ticket_booking
)

# =============================================================================
# TODO 1: Group Specialist Tools
# =============================================================================
SCOUT_TOOLS = [search_movies, get_movie_details]
BOOKING_TOOLS = [find_showtimes, check_seat_availability, book_movie_tickets, cancel_ticket_booking]

# =============================================================================
# TODO 2: Define Specialist Prompts & Execution
# =============================================================================
def movie_scout_agent(query: str) -> str:
    """Specialist agent focused only on movie recommendations and descriptions."""
    raise NotImplementedError("TODO 2A: Implement movie_scout_agent()")

def booking_officer_agent(query: str) -> str:
    """Specialist agent focused only on showtimes, seats, and ticket reservations."""
    raise NotImplementedError("TODO 2B: Implement booking_officer_agent()")

# =============================================================================
# TODO 3: Implement Supervisor Router
# =============================================================================
def run_custom_deep_agent(user_query: str) -> str:
    """
    Supervisor router:
    Analyze user query -> decide if it belongs to Movie Scout, Booking Officer, or both!
    """
    raise NotImplementedError("TODO 3: Implement supervisor router in run_custom_deep_agent()")

if __name__ == "__main__":
    print("Testing custom DeepAgent...")
    try:
        res = run_custom_deep_agent("Find me an action movie and book 2 seats")
        print(res)
    except NotImplementedError as e:
        print("\nReady for you to build! 👇")
        print(e)
