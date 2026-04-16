from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from datetime import datetime

app = Flask(__name__)
CORS(app)

conn = sqlite3.connect("focus.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS focus_data (
id INTEGER PRIMARY KEY AUTOINCREMENT,
idle INTEGER,
window TEXT,
timestamp TEXT
)
""")

data_store = {"idle": 0, "window": "", "switches": 0, "timestamp": ""}

@app.route("/update", methods=["POST"])
def update():
    global data_store
    data = request.json

    data_store["idle"] = data.get("idle", 0)
    data_store["window"] = data.get("window", "")
    data_store["switches"] = data.get("switches", 0)

    # 🔥 REAL TIME
    current_time = datetime.now().strftime("%H:%M:%S")
    data_store["timestamp"] = current_time

    cursor.execute(
        "INSERT INTO focus_data (idle, window, timestamp) VALUES (?, ?, ?)",
        (data_store["idle"], data_store["window"], current_time)
    )
    conn.commit()

    return jsonify({"status": "ok"})

@app.route("/get", methods=["GET"])
def get():
    return jsonify(data_store)

@app.route("/history", methods=["GET"])
def history():
    cursor.execute("SELECT * FROM focus_data ORDER BY id DESC")
    return jsonify(cursor.fetchall())

app.run(debug=True)