from flask import Flask, request, jsonify, render_template
import os
import sqlite3
from ocr import extract_text
from chatbot import get_reply
from report import generate_report

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# DATABASE
def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS records
                 (id INTEGER PRIMARY KEY, image TEXT, result TEXT, text TEXT)''')
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    return render_template("index.html")

# CHAT
@app.route("/chat", methods=["POST"])
def chat():
    msg = request.json.get("message")
    return jsonify({"reply": get_reply(msg)})

# IMAGE PREDICTION (DUMMY)
@app.route("/predict", methods=["POST"])
def predict():
    file = request.files["file"]
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    prediction = "Skin disease detected (demo)"

    return jsonify({"prediction": prediction, "file": path})

# OCR
@app.route("/ocr", methods=["POST"])
def ocr_route():
    file = request.files["file"]
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    text = extract_text(path)

    return jsonify({"text": text})

# REPORT
@app.route("/report", methods=["POST"])
def report():
    data = request.json
    generate_report(data)

    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("INSERT INTO records (image, result, text) VALUES (?, ?, ?)",
              (data["image"], data["result"], data["text"]))
    conn.commit()
    conn.close()

    return jsonify({"msg": "Report created"})

if __name__ == "__main__":
    app.run(debug=True) 