# db.py
import sqlite3
from datetime import datetime

DB_NAME = "house_data.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            area REAL,
            bedrooms INTEGER,
            bathrooms INTEGER,
            stories INTEGER,
            mainroad TEXT,
            guestroom TEXT,
            basement TEXT,
            hotwaterheating TEXT,
            airconditioning TEXT,
            parking INTEGER,
            prefarea TEXT,
            furnishingstatus TEXT,
            predicted_price REAL,
            timestamp TEXT
        )
    """)
    conn.commit()
    conn.close()

def insert_prediction(data: dict, price: float):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO predictions (
            area, bedrooms, bathrooms, stories,
            mainroad, guestroom, basement, hotwaterheating,
            airconditioning, parking, prefarea, furnishingstatus,
            predicted_price, timestamp
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["area"], data["bedrooms"], data["bathrooms"], data["stories"],
        data["mainroad"], data["guestroom"], data["basement"], data["hotwaterheating"],
        data["airconditioning"], data["parking"], data["prefarea"], data["furnishingstatus"],
        price, datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))
    conn.commit()
    conn.close()

def fetch_all():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT * FROM predictions ORDER BY id DESC")
    rows = cur.fetchall()
    conn.close()
    return rows
