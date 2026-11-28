"""
Tools adapter wrapping backend functions with LangChain's @tool decorator.
You can import and use these directly in your LangChain agents!
"""
from typing import List, Optional

try:
    from langchain_core.tools import tool
except ImportError:
    # Graceful fallback decorator if langchain is not yet installed in active python env
    def tool(func):
        func.name = func.__name__
        func.invoke = lambda args: func(**args) if isinstance(args, dict) else func(args)
        return func

from backend import services

@tool
def search_movies(city: Optional[str] = None, genre: Optional[str] = None) -> str:
    """
    Search and list movies available in BookMyShow.
    Optional filters:
    - city: e.g. 'Mumbai', 'Bengaluru', 'Delhi'
    - genre: e.g. 'Action', 'Sci-Fi', 'Drama'
    """
    movies = services.list_movies(city=city, genre=genre)
    if not movies:
        return "No movies found matching the criteria."
    
    summary = []
    for m in movies:
        summary.append(f"• {m['title']} (Rating: {m['rating']}/10, Duration: {m['duration_mins']}m, Genre: {', '.join(m['genre'])})")
    return "\n".join(summary)

@tool
def get_movie_details(movie_name_or_id: str) -> str:
    """
    Get in-depth synopsis, duration, rating, and languages for a specific movie.
    """
    m = services.get_movie_details(movie_name_or_id)
    if not m:
        return f"Movie '{movie_name_or_id}' was not found in the catalog."
    return (
        f"Title: {m['title']}\n"
        f"Rating: {m['rating']}/10\n"
        f"Duration: {m['duration_mins']} mins\n"
        f"Genre: {', '.join(m['genre'])}\n"
        f"Languages: {', '.join(m['languages'])}\n"
        f"Synopsis: {m['description']}"
    )

@tool
def find_showtimes(movie_name: Optional[str] = None, city: Optional[str] = None) -> str:
    """
    Find showtimes, theaters, screen formats (IMAX, Dolby Atmos), and ticket pricing in a city.
    """
    shows = services.get_theaters_and_shows(movie_id_or_title=movie_name, city=city)
    if not shows:
        return f"No shows found for movie '{movie_name}' in city '{city}'."
    
    lines = []
    for s in shows:
        lines.append(
            f"Show ID: {s['show_id']} | Movie: {s['movie_title']} | Theater: {s['theater_name']} ({s['city']}) | "
            f"Time: {s['show_time']} | Screen: {s['screen_type']} | "
            f"Silver: ₹{s['pricing']['Silver']}, Gold: ₹{s['pricing']['Gold']}, Platinum: ₹{s['pricing']['Platinum']}"
        )
    return "\n".join(lines)

@tool
def check_seat_availability(show_id: str) -> str:
    """
    Check available and booked seats for a particular show_id (e.g. 'sh-101').
    Returns seat layout summary and sample available seat numbers.
    """
    data = services.get_show_seats(show_id)
    if "error" in data:
        return data["error"]
    
    avail_seats = [s["seat_id"] for s in data["seats"] if not s["is_booked"]]
    return (
        f"Show: {data['movie_title']} at {data['theater_name']} ({data['show_time']})\n"
        f"Total Seats: {data['total_seats']} | Available Seats: {data['available_seats']}\n"
        f"Sample Available Seats: {', '.join(avail_seats[:15])}..."
    )

@tool
def book_movie_tickets(show_id: str, seat_ids: List[str], user_name: str, user_email: str) -> str:
    """
    Book movie tickets for a show.
    Parameters:
    - show_id: ID of the show (e.g. 'sh-101')
    - seat_ids: List of seat codes (e.g. ['E1', 'E2'])
    - user_name: Name of the person booking
    - user_email: Contact email for ticket delivery
    """
    res = services.book_tickets(show_id=show_id, seat_ids=seat_ids, user_name=user_name, user_email=user_email)
    if not res.get("success"):
        return f"Booking Failed: {res.get('error')}"
    
    return (
        f"🎉 Booking Confirmed!\n"
        f"Booking ID: {res['booking_id']}\n"
        f"Movie: {res['movie_title']} ({res['show_time']})\n"
        f"Theater: {res['theater_name']} ({res['city']})\n"
        f"Seats: {', '.join(res['seat_ids'])}\n"
        f"Total Paid: INR {res['total_amount']}\n"
        f"Booked For: {res['user_name']} ({res['user_email']})"
    )

@tool
def cancel_ticket_booking(booking_id: str) -> str:
    """
    Cancel an existing movie ticket booking by reference ID (e.g. 'BMS-XXXXXXXX').
    """
    res = services.cancel_booking(booking_id)
    if not res.get("success"):
        return f"Cancellation Failed: {res.get('error')}"
    return res["message"]

BOOKING_TOOLS = [
    search_movies,
    get_movie_details,
    find_showtimes,
    check_seat_availability,
    book_movie_tickets,
    cancel_ticket_booking
]
