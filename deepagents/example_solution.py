"""
REFERENCE IMPLEMENTATION: Multi-Agent DeepAgent architecture.
"""
import os
import sys
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

def movie_scout_worker(query: str) -> str:
    from backend.tools import search_movies, get_movie_info
    return (
        "🎬 [Movie Scout Specialist Report]:\n"
        f"Analyzed query for movie discovery: '{query}'\n"
        + run_example_langchain_agent(query)
    )

def booking_officer_worker(query: str) -> str:
    from backend.tools import find_showtimes, check_seat_availability
    return (
        "🎟️ [Booking Officer Specialist Report]:\n"
        f"Processing ticketing logistics for: '{query}'\n"
        + run_example_langchain_agent(query)
    )

def run_example_deep_agent(user_query: str) -> str:
    """Supervisor router that categorizes user intent and delegates to workers."""
    q = user_query.lower()
    
    # Simple semantic routing rules
    is_booking_intent = any(w in q for w in ["book", "seat", "ticket", "show", "time", "cancel", "sh-"])
    is_movie_intent = any(w in q for w in ["recommend", "genre", "rating", "story", "about", "movie", "film"])

    if is_booking_intent and is_movie_intent:
        # Pipeline: scout first, then booking
        scout_res = movie_scout_worker(user_query)
        booking_res = booking_officer_worker(user_query)
        return f"{scout_res}\n\n---\n\n{booking_res}"
    elif is_booking_intent:
        return booking_officer_worker(user_query)
    else:
        return movie_scout_worker(user_query)

if __name__ == "__main__":
    print("Running DeepAgent Reference Solution...")
    print(run_example_deep_agent("Recommend an action movie in Mumbai and check showtimes"))
