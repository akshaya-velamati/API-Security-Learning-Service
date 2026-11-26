import requests

from fastapi import FastAPI
import sqlite3

app = FastAPI(
    title="API Security Learning Service",
    description="Deliberately vulnerable API for security testing",
    version="1.0"
)

@app.get("/")
def home():
    return {
        "message": "API Security Learning Service is running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# BOLA / IDOR demonstration
users = {
    1: {"id": 1, "name": "Alice", "email": "alice@example.com"},
    2: {"id": 2, "name": "Bob", "email": "bob@example.com"}
}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return users[user_id]


# Initialize local demonstration database
def setup_database():
    conn = sqlite3.connect("demo.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT,
            email TEXT
        )
    """)
    conn.executemany(
        "INSERT OR IGNORE INTO users VALUES (?, ?, ?)",
        [
            (1, "Alice", "alice@example.com"),
            (2, "Bob", "bob@example.com")
        ]
    )
    conn.commit()
    conn.close()

setup_database()


# Intentionally vulnerable SQL Injection endpoint
@app.get("/search-users")
def search_users(name: str):
    conn = sqlite3.connect("demo.db")
    query = f"SELECT * FROM users WHERE name = '{name}'"
    results = conn.execute(query).fetchall()
    conn.close()

    return {"results": results}

from fastapi import HTTPException

@app.get("/login")
def login(username: str, password: str):
    if username in ["alice", "bob"]:
        return {
            "message": "Login successful",
            "username": username
        }

    raise HTTPException(
        status_code=401,
        detail="Invalid username"
    )

@app.get("/debug")
def debug_info():
    return {
        "debug_mode": True,
        "database": "SQLite",
        "database_file": "demo.db",
        "environment": "development",
        "message": "Internal configuration exposed"
    }

@app.get("/generate-data")
def generate_data(count: int = 10):
    data = []

    for i in range(count):
        data.append({
            "id": i + 1,
            "message": "Sample data"
        })

    return {
        "total_records": len(data),
        "data": data
    }

@app.get("/admin/users")
def admin_users():
    return {
        "message": "Admin access granted",
        "users": list(users.values())
    }

@app.get("/fetch-url")
def fetch_url(url: str):
    try:
        response = requests.get(url, timeout=5)

        return {
            "requested_url": url,
            "status_code": response.status_code,
            "message": "URL fetched successfully"
        }

    except requests.RequestException:
        return {
            "error": "Unable to fetch URL"
        }

@app.get("/api/v1/users")
def old_api_users():
    return {
        "version": "1.0",
        "message": "This is an outdated API endpoint",
        "users": list(users.values())
    }

@app.get("/profile/{user_id}")
def get_profile(user_id: int):
    profiles = {
        1: {
            "id": 1,
            "name": "Alice",
            "email": "alice@example.com",
            "role": "admin"
        },
        2: {
            "id": 2,
            "name": "Bob",
            "email": "bob@example.com",
            "role": "user"
        }
    }

    return profiles.get(user_id, {"error": "User not found"})

@app.get("/book-ticket")
def book_ticket(quantity: int = 1):
    return {
        "message": "Tickets booked successfully",
        "quantity": quantity
    }