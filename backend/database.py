"""
Database layer with SQLite and realistic seed data for movies, theaters, shows, and seats.
"""
import sqlite3
import os
import json
from datetime import datetime, timedelta

DB_PATH = os.path.join(os.path.dirname(__file__), "bookmyshow.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executescript("""
    CREATE TABLE IF NOT EXISTS movies (
        id TEXT PRIMARY KEY,
        title TEXT NOT NULL,
        genre TEXT NOT NULL,
        duration_mins INTEGER,
        rating REAL,
        languages TEXT NOT NULL,
        description TEXT,
        poster_url TEXT,
        release_date TEXT
    );

    CREATE TABLE IF NOT EXISTS theaters (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        city TEXT NOT NULL,
        location TEXT,
        screen_types TEXT
    );

    CREATE TABLE IF NOT EXISTS shows (
        id TEXT PRIMARY KEY,
        movie_id TEXT NOT NULL,
        theater_id TEXT NOT NULL,
        show_time TEXT NOT NULL,
        screen_type TEXT NOT NULL,
        price_silver REAL,
        price_gold REAL,
        price_platinum REAL,
        FOREIGN KEY (movie_id) REFERENCES movies(id),
        FOREIGN KEY (theater_id) REFERENCES theaters(id)
    );

    CREATE TABLE IF NOT EXISTS seats (
        id TEXT PRIMARY KEY,
        show_id TEXT NOT NULL,
        seat_id TEXT NOT NULL,
        seat_row TEXT NOT NULL,
        seat_number INTEGER NOT NULL,
        category TEXT NOT NULL,
        price REAL NOT NULL,
        is_booked INTEGER DEFAULT 0,
        FOREIGN KEY (show_id) REFERENCES shows(id)
    );

    CREATE TABLE IF NOT EXISTS bookings (
        booking_id TEXT PRIMARY KEY,
        show_id TEXT NOT NULL,
        user_name TEXT NOT NULL,
        user_email TEXT NOT NULL,
        seat_ids TEXT NOT NULL,
        total_amount REAL NOT NULL,
        status TEXT NOT NULL,
        booking_time TEXT NOT NULL,
        FOREIGN KEY (show_id) REFERENCES shows(id)
    );
    """)

    # Seed data if movies table is empty
    cursor.execute("SELECT COUNT(*) FROM movies")
    if cursor.fetchone()[0] == 0:
        seed_data(cursor)

    conn.commit()
    conn.close()

def seed_data(cursor):
    movies = [
        (
            "m-1", "Dune: Part Two", json.dumps(["Action", "Sci-Fi", "Adventure"]),
            166, 8.8, json.dumps(["English", "Hindi", "Tamil"]),
            "Paul Atreides unites with Chani and the Fremen while seeking revenge against the conspirators who destroyed his family.",
            "https://images.unsplash.com/photo-1534447677768-be436bb09401?w=500&q=80",
            "2024-03-01"
        ),
        (
            "m-2", "Oppenheimer", json.dumps(["Biography", "Drama", "History"]),
            180, 8.9, json.dumps(["English", "Hindi"]),
            "The story of American scientist J. Robert Oppenheimer and his role in the development of the atomic bomb.",
            "https://images.unsplash.com/photo-1440404653325-ab127d49abc1?w=500&q=80",
            "2023-07-21"
        ),
        (
            "m-3", "Interstellar", json.dumps(["Adventure", "Drama", "Sci-Fi"]),
            169, 8.7, json.dumps(["English", "Hindi"]),
            "When Earth becomes uninhabitable in the future, a farmer and ex-NASA pilot is tasked to pilot a spacecraft.",
            "https://images.unsplash.com/photo-1506703719100-a0f3a48c0f86?w=500&q=80",
            "2014-11-07"
        ),
        (
            "m-4", "Spiderman: Across the Spider-Verse", json.dumps(["Animation", "Action", "Adventure"]),
            140, 8.7, json.dumps(["English", "Hindi", "Tamil", "Telugu"]),
            "Miles Morales catapults across the Multiverse, where he encounters a team of Spider-People charged with protecting its very existence.",
            "https://images.unsplash.com/photo-1635805737707-575885ab0820?w=500&q=80",
            "2023-06-02"
        ),
        (
            "m-5", "The Dark Knight", json.dumps(["Action", "Crime", "Drama"]),
            152, 9.0, json.dumps(["English", "Hindi"]),
            "When the menace known as the Joker wreaks havoc and chaos on Gotham, Batman must accept one of the greatest psychological and physical tests.",
            "https://images.unsplash.com/photo-1509198397868-475647b2a1e5?w=500&q=80",
            "2008-07-18"
        )
    ]
    cursor.executemany("INSERT INTO movies VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", movies)

    theaters = [
        ("t-1", "PVR INOX: Phoenix Palladium", "Mumbai", "Lower Parel, Mumbai", json.dumps(["IMAX 3D", "4DX", "Dolby Atmos"])),
        ("t-2", "Cinepolis: Viviana Mall", "Mumbai", "Thane, Mumbai", json.dumps(["Dolby Atmos", "2D"])),
        ("t-3", "PVR: Forum Koramangala", "Bengaluru", "Koramangala, Bengaluru", json.dumps(["IMAX", "Dolby Atmos", "Gold Class"])),
        ("t-4", "INOX: Garuda Mall", "Bengaluru", "Magrath Road, Bengaluru", json.dumps(["2D", "Dolby Atmos"])),
        ("t-5", "PVR: Select Citywalk", "Delhi", "Saket, New Delhi", json.dumps(["IMAX", "Dolby Atmos", "Director's Cut"]))
    ]
    cursor.executemany("INSERT INTO theaters VALUES (?, ?, ?, ?, ?)", theaters)

    shows = [
        ("sh-101", "m-1", "t-1", "Today 15:30", "IMAX 3D", 250.0, 450.0, 750.0),
        ("sh-102", "m-1", "t-1", "Today 19:45", "IMAX 3D", 280.0, 500.0, 850.0),
        ("sh-103", "m-1", "t-3", "Today 18:00", "IMAX", 240.0, 420.0, 650.0),
        ("sh-104", "m-2", "t-3", "Today 20:30", "Dolby Atmos", 220.0, 380.0, 600.0),
        ("sh-105", "m-3", "t-5", "Today 17:00", "IMAX", 250.0, 400.0, 700.0),
        ("sh-106", "m-4", "t-2", "Today 16:15", "Dolby Atmos", 200.0, 350.0, 500.0),
        ("sh-107", "m-5", "t-4", "Today 21:00", "Dolby Atmos", 210.0, 360.0, 550.0)
    ]
    cursor.executemany("INSERT INTO shows VALUES (?, ?, ?, ?, ?, ?, ?, ?)", shows)

    # Generate seats for each show (Rows A-D: Silver, E-G: Gold, H-I: Platinum)
    rows_categories = [
        ('A', 'Silver', 'price_silver'),
        ('B', 'Silver', 'price_silver'),
        ('C', 'Silver', 'price_silver'),
        ('D', 'Silver', 'price_silver'),
        ('E', 'Gold', 'price_gold'),
        ('F', 'Gold', 'price_gold'),
        ('G', 'Gold', 'price_gold'),
        ('H', 'Platinum', 'price_platinum'),
        ('I', 'Platinum', 'price_platinum'),
    ]

    for show in shows:
        sh_id = show[0]
        prices = {'price_silver': show[5], 'price_gold': show[6], 'price_platinum': show[7]}
        seat_records = []
        for row, cat, price_key in rows_categories:
            for num in range(1, 9):
                seat_code = f"{row}{num}"
                # mark a few seats already booked for realism
                is_booked = 1 if (row in ['E', 'H'] and num in [3, 4]) else 0
                seat_records.append((
                    f"{sh_id}_{seat_code}",
                    sh_id,
                    seat_code,
                    row,
                    num,
                    cat,
                    prices[price_key],
                    is_booked
                ))
        cursor.executemany("INSERT INTO seats VALUES (?, ?, ?, ?, ?, ?, ?, ?)", seat_records)

# Ensure initialized
if __name__ == "__main__":
    init_db()
    print("Database initialized successfully!")
