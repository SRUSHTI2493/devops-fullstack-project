from flask import Flask, jsonify
from flask_cors import CORS
from db import get_db_connection

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return jsonify({"message": "Backend is running 🚀"})

@app.route("/api/products")
def get_products():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name, price FROM products;")
    rows = cur.fetchall()
    cur.close()
    conn.close()

    return jsonify([
        {"id": r[0], "name": r[1], "price": r[2]}
        for r in rows
    ])

if __name__ == "__main__":
    print("✅ Real backend with Postgres started on port 5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
