from flask import Flask, request, jsonify, render_template
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "coffee_ratings.db")

app = Flask(__name__, static_folder="static", template_folder="templates")

COFFEE_ITEMS = [
    {"name": "Espresso", "description": "Strong and concentrated."},
    {"name": "Latte", "description": "Creamy and smooth."},
    {"name": "Cappuccino", "description": "Balanced coffee with foam."},
    {"name": "Cold Brew", "description": "Slow-steeped and mellow."},
]

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS coffee_ratings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    votes INTEGER NOT NULL DEFAULT 0
);
"""


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    os.makedirs(BASE_DIR, exist_ok=True)
    conn = get_db_connection()
    conn.execute(CREATE_TABLE_SQL)
    existing = conn.execute("SELECT name FROM coffee_ratings").fetchall()
    existing_names = {row["name"] for row in existing}
    for item in COFFEE_ITEMS:
        if item["name"] not in existing_names:
            conn.execute(
                "INSERT INTO coffee_ratings (name, votes) VALUES (?, ?)",
                (item["name"], 0),
            )
    conn.commit()
    conn.close()


@app.before_first_request
def setup_database():
    init_db()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/coffee", methods=["GET"])
def get_coffee_items():
    conn = get_db_connection()
    rows = conn.execute("SELECT name, votes FROM coffee_ratings ORDER BY id").fetchall()
    conn.close()
    items = [
        {"name": row["name"], "votes": row["votes"]}
        for row in rows
    ]
    return jsonify(items)


@app.route("/api/coffee/vote", methods=["POST"])
def vote_coffee():
    data = request.get_json(silent=True)
    if not data or "name" not in data:
        return jsonify({"error": "Request must include a coffee 'name'."}), 400

    name = data["name"].strip()
    if not name:
        return jsonify({"error": "Coffee name cannot be empty."}), 400

    conn = get_db_connection()
    cursor = conn.execute(
        "UPDATE coffee_ratings SET votes = votes + 1 WHERE name = ?",
        (name,),
    )
    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "Coffee item not found."}), 404

    conn.commit()
    row = conn.execute(
        "SELECT name, votes FROM coffee_ratings WHERE name = ?",
        (name,),
    ).fetchone()
    conn.close()

    return jsonify({"name": row["name"], "votes": row["votes"]})


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5002, debug=True)
