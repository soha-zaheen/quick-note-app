from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)

# Create database
def init_db():
    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/notes', methods=['GET'])
def get_notes():
    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM notes ORDER BY id DESC")
    notes = cursor.fetchall()

    conn.close()

    return jsonify([
        {"id": note[0], "content": note[1]}
        for note in notes
    ])

@app.route('/notes', methods=['POST'])
def add_note():
    data = request.json
    content = data.get('content')

    if not content:
        return jsonify({"error": "Note cannot be empty"}), 400

    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO notes (content) VALUES (?)",
        (content,)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Note saved successfully"}), 201

if __name__ == '__main__':
    app.run(debug=True)