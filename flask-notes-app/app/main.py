from flask import Flask, request, render_template, jsonify
import mysql.connector
import os

app = Flask(__name__)

# Read database config from env vars
DB_HOST = os.environ.get("DB_HOST", "db")
DB_USER = os.environ.get("DB_USER", "root")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "")
DB_NAME = os.environ.get("DB_NAME", "notesdb")

def get_db_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

@app.route("/")
def index():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, content, created_at FROM notes ORDER BY created_at DESC")
    notes = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("index.html", notes=notes)

@app.route("/notes", methods=["POST"])
def add_note():
    content = request.form.get("content") or request.json.get("content")
    if not content.strip():
        return "Note cannot be empty", 400
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO notes (content) VALUES (%s)", (content,))
    conn.commit()
    cursor.close()
    conn.close()
    return "Note added!", 201

@app.route("/notes", methods=["GET"])
def get_notes():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, content, created_at FROM notes ORDER BY created_at DESC")
    notes = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(notes)

@app.route("/healthz")
def health():
    try:
        conn = get_db_connection()
        conn.ping()
        conn.close()
        return "OK", 200
    except:
        return "DB not ready", 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
