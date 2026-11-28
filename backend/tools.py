"""
Standard Python tools exposed for LLM agents (LangChain, LangGraph, DeepAgents).
These functions have explicit type annotations and docstrings for function calling.
"""
from typing import List, Optional, Dict, Any
from backend import services

def search_movies(city: Optional[str] = None, genre: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    Search and list available movies in BookMyShow.
    Filter optionally by city (e.g. 'Mumbai', 'Bengaluru', 'Delhi') and genre (e.g. 'Action', 'Sci-Fi').
    """
    return services.list_movies(city=city, genre=genre)

def get_movie_info(movie_name_or_id: str) -> Dict[str, Any]:
    """
    Get detailed information about a specific movie including synopsis, rating, duration, and languages.
    """
    details = services.get_movie_details(movie_name_or_id)
    if not details:
        return {"error": f"Movie '{movie_name_or_id}' was not found in the catalog."}
    return details

def find_showtimes(movie_name: Optional[str] = None, city: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    Find showtimes, theaters, screen formats (IMAX, Dolby Atmos), and ticket tier prices for a movie in a specific city.
    """
    return services.get_theaters_and_shows(movie_id_or_title=movie_name, city=city)

def check_seat_availability(show_id: str) -> Dict[str, Any]:
    """
    Check the seat layout, available/booked seats, and pricing for a particular show_id (e.g. 'sh-101').
    """
    return services.get_show_seats(show_id)

def book_movie_tickets(show_id: str, seat_ids: List[str], user_name: str, user_email: str) -> Dict[str, Any]:
    """
    Reserve and book selected seats for a show in BookMyShow.
    Requires show_id, seat_ids list (e.g. ['E1', 'E2']), user_name, and user_email.
    """
    return services.book_tickets(show_id=show_id, seat_ids=seat_ids, user_name=user_name, user_email=user_email)

def get_booking_status(booking_id: str) -> Dict[str, Any]:
    """
    Retrieve booking confirmation details and ticket status using a booking reference ID (e.g. 'BMS-A1B2C3D4').
    """
    booking = services.get_booking(booking_id)
    if not booking:
        return {"error": f"Booking '{booking_id}' not found."}
    return booking

def cancel_ticket_booking(booking_id: str) -> Dict[str, Any]:
    """
    Cancel an existing movie ticket booking and release the seats back to available inventory.
    """
    return services.cancel_booking(booking_id)

# List of all tools ready for LangChain `@tool` or agent binding
ALL_TOOLS = [
    search_movies,
    get_movie_info,
    find_showtimes,
    check_seat_availability,
    book_movie_tickets,
    get_booking_status,
    cancel_ticket_booking
]
