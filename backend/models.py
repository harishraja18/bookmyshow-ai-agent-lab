"""
Data models for BookMyShow-like ticketing system.
"""
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class Movie(BaseModel):
    id: str
    title: str
    genre: List[str]
    duration_mins: int
    rating: float
    languages: List[str]
    description: str
    poster_url: str
    release_date: str

class Theater(BaseModel):
    id: str
    name: str
    city: str
    location: str
    screen_types: List[str]  # IMAX, 4DX, Dolby Atmos, 2D

class Show(BaseModel):
    id: str
    movie_id: str
    theater_id: str
    movie_title: str
    theater_name: str
    city: str
    show_time: str
    screen_type: str
    price_silver: float
    price_gold: float
    price_platinum: float

class Seat(BaseModel):
    seat_id: str
    row: str
    number: int
    category: str  # Silver, Gold, Platinum
    price: float
    is_booked: bool

class BookingRequest(BaseModel):
    show_id: str
    user_name: str
    user_email: str
    seat_ids: List[str]

class Booking(BaseModel):
    booking_id: str
    show_id: str
    movie_title: str
    theater_name: str
    city: str
    show_time: str
    user_name: str
    user_email: str
    seat_ids: List[str]
    total_amount: float
    status: str  # CONFIRMED, CANCELLED
    booking_time: str
