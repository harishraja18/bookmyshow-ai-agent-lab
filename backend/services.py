"""
Business logic services for BookMyShow backend.
"""
import json
import uuid
from datetime import datetime
from typing import List, Dict, Any, Optional
from backend.database import get_connection

def get_all_cities() -> List[str]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT city FROM theaters ORDER BY city")
    rows = cursor.fetchall()
    conn.close()
    return [row["city"] for row in rows]

def list_movies(city: Optional[str] = None, genre: Optional[str] = None) -> List[Dict[str, Any]]:
    conn = get_connection()
    cursor = conn.cursor()
    
    query = """
    SELECT DISTINCT m.id, m.title, m.genre, m.duration_mins, m.rating, 
                    m.languages, m.description, m.poster_url, m.release_date
    FROM movies m
    """
    params = []

    if city:
        query += """
        JOIN shows s ON m.id = s.movie_id
        JOIN theaters t ON s.theater_id = t.id
        WHERE LOWER(t.city) = LOWER(?)
        """
        params.append(city)

    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()

    result = []
    for r in rows:
        genres = json.loads(r["genre"])
        if genre and genre.lower() not in [g.lower() for g in genres]:
            continue
        result.append({
            "id": r["id"],
            "title": r["title"],
            "genre": genres,
            "duration_mins": r["duration_mins"],
            "rating": r["rating"],
            "languages": json.loads(r["languages"]),
            "description": r["description"],
            "poster_url": r["poster_url"],
            "release_date": r["release_date"]
        })
    return result

def get_movie_details(movie_id_or_title: str) -> Optional[Dict[str, Any]]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM movies WHERE id = ? OR LOWER(title) LIKE LOWER(?) LIMIT 1",
        (movie_id_or_title, f"%{movie_id_or_title}%")
    )
    row = cursor.fetchone()
    conn.close()

    if not row:
        return None

    return {
        "id": row["id"],
        "title": row["title"],
        "genre": json.loads(row["genre"]),
        "duration_mins": row["duration_mins"],
        "rating": row["rating"],
        "languages": json.loads(row["languages"]),
        "description": row["description"],
        "poster_url": row["poster_url"],
        "release_date": row["release_date"]
    }

def get_theaters_and_shows(movie_id_or_title: Optional[str] = None, city: Optional[str] = None) -> List[Dict[str, Any]]:
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT s.id as show_id, s.show_time, s.screen_type, s.price_silver, s.price_gold, s.price_platinum,
           m.id as movie_id, m.title as movie_title, m.rating as movie_rating,
           t.id as theater_id, t.name as theater_name, t.city, t.location
    FROM shows s
    JOIN movies m ON s.movie_id = m.id
    JOIN theaters t ON s.theater_id = t.id
    WHERE 1=1
    """
    params = []

    if movie_id_or_title:
        query += " AND (m.id = ? OR LOWER(m.title) LIKE LOWER(?))"
        params.extend([movie_id_or_title, f"%{movie_id_or_title}%"])

    if city:
        query += " AND LOWER(t.city) = LOWER(?)"
        params.append(city)

    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()

    results = []
    for r in rows:
        results.append({
            "show_id": r["show_id"],
            "movie_id": r["movie_id"],
            "movie_title": r["movie_title"],
            "movie_rating": r["movie_rating"],
            "theater_id": r["theater_id"],
            "theater_name": r["theater_name"],
            "city": r["city"],
            "location": r["location"],
            "show_time": r["show_time"],
            "screen_type": r["screen_type"],
            "pricing": {
                "Silver": r["price_silver"],
                "Gold": r["price_gold"],
                "Platinum": r["price_platinum"]
            }
        })
    return results

def get_show_seats(show_id: str) -> Dict[str, Any]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT s.id, s.show_time, s.screen_type, m.title as movie_title, t.name as theater_name, t.city
    FROM shows s
    JOIN movies m ON s.movie_id = m.id
    JOIN theaters t ON s.theater_id = t.id
    WHERE s.id = ?
    """, (show_id,))
    show_info = cursor.fetchone()
    if not show_info:
        conn.close()
        return {"error": f"Show {show_id} not found"}

    cursor.execute("""
    SELECT seat_id, seat_row, seat_number, category, price, is_booked
    FROM seats
    WHERE show_id = ?
    ORDER BY seat_row, seat_number
    """, (show_id,))
    rows = cursor.fetchall()
    conn.close()

    seats = []
    available_count = 0
    for r in rows:
        is_booked = bool(r["is_booked"])
        if not is_booked:
            available_count += 1
        seats.append({
            "seat_id": r["seat_id"],
            "row": r["seat_row"],
            "number": r["seat_number"],
            "category": r["category"],
            "price": r["price"],
            "is_booked": is_booked
        })

    return {
        "show_id": show_id,
        "movie_title": show_info["movie_title"],
        "theater_name": show_info["theater_name"],
        "city": show_info["city"],
        "show_time": show_info["show_time"],
        "screen_type": show_info["screen_type"],
        "total_seats": len(seats),
        "available_seats": available_count,
        "seats": seats
    }

def book_tickets(show_id: str, seat_ids: List[str], user_name: str, user_email: str) -> Dict[str, Any]:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT s.id, s.show_time, m.title as movie_title, t.name as theater_name, t.city
    FROM shows s
    JOIN movies m ON s.movie_id = m.id
    JOIN theaters t ON s.theater_id = t.id
    WHERE s.id = ?
    """, (show_id,))
    show_info = cursor.fetchone()
    if not show_info:
        conn.close()
        return {"success": False, "error": f"Show ID '{show_id}' not found."}

    # Verify seats availability
    placeholders = ",".join(["?"] * len(seat_ids))
    cursor.execute(f"""
    SELECT seat_id, price, is_booked, category
    FROM seats
    WHERE show_id = ? AND seat_id IN ({placeholders})
    """, [show_id] + seat_ids)
    found_seats = cursor.fetchall()

    if len(found_seats) != len(seat_ids):
        conn.close()
        return {"success": False, "error": "One or more seat numbers were not found in this show layout."}

    already_booked = [s["seat_id"] for s in found_seats if s["is_booked"] == 1]
    if already_booked:
        conn.close()
        return {"success": False, "error": f"Seats already booked: {', '.join(already_booked)}"}

    total_amount = sum(s["price"] for s in found_seats)
    booking_id = f"BMS-{uuid.uuid4().hex[:8].upper()}"
    booking_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Mark seats as booked
    cursor.execute(f"""
    UPDATE seats SET is_booked = 1
    WHERE show_id = ? AND seat_id IN ({placeholders})
    """, [show_id] + seat_ids)

    # Insert booking record
    cursor.execute("""
    INSERT INTO bookings (booking_id, show_id, user_name, user_email, seat_ids, total_amount, status, booking_time)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        booking_id,
        show_id,
        user_name,
        user_email,
        json.dumps(seat_ids),
        total_amount,
        "CONFIRMED",
        booking_time
    ))

    conn.commit()
    conn.close()

    return {
        "success": True,
        "booking_id": booking_id,
        "movie_title": show_info["movie_title"],
        "theater_name": show_info["theater_name"],
        "city": show_info["city"],
        "show_time": show_info["show_time"],
        "user_name": user_name,
        "user_email": user_email,
        "seat_ids": seat_ids,
        "total_amount": total_amount,
        "status": "CONFIRMED",
        "booking_time": booking_time,
        "qr_code_mock": f"https://api.qrserver.com/v1/create-qr-code/?size=150x150&data={booking_id}"
    }

def get_booking(booking_id: str) -> Optional[Dict[str, Any]]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT b.*, s.show_time, m.title as movie_title, t.name as theater_name, t.city
    FROM bookings b
    JOIN shows s ON b.show_id = s.id
    JOIN movies m ON s.movie_id = m.id
    JOIN theaters t ON s.theater_id = t.id
    WHERE b.booking_id = ?
    """, (booking_id,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        return None

    return {
        "booking_id": row["booking_id"],
        "show_id": row["show_id"],
        "movie_title": row["movie_title"],
        "theater_name": row["theater_name"],
        "city": row["city"],
        "show_time": row["show_time"],
        "user_name": row["user_name"],
        "user_email": row["user_email"],
        "seat_ids": json.loads(row["seat_ids"]),
        "total_amount": row["total_amount"],
        "status": row["status"],
        "booking_time": row["booking_time"]
    }

def cancel_booking(booking_id: str) -> Dict[str, Any]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM bookings WHERE booking_id = ?", (booking_id,))
    b = cursor.fetchone()
    if not b:
        conn.close()
        return {"success": False, "error": f"Booking ID {booking_id} not found"}

    if b["status"] == "CANCELLED":
        conn.close()
        return {"success": False, "error": "Booking is already cancelled"}

    seat_ids = json.loads(b["seat_ids"])
    placeholders = ",".join(["?"] * len(seat_ids))
    
    # Release seats
    cursor.execute(f"""
    UPDATE seats SET is_booked = 0
    WHERE show_id = ? AND seat_id IN ({placeholders})
    """, [b["show_id"]] + seat_ids)

    # Update booking status
    cursor.execute("UPDATE bookings SET status = 'CANCELLED' WHERE booking_id = ?", (booking_id,))
    conn.commit()
    conn.close()

    return {
        "success": True,
        "message": f"Booking {booking_id} cancelled successfully. Refund of INR {b['total_amount']} initiated.",
        "booking_id": booking_id,
        "status": "CANCELLED"
    }
