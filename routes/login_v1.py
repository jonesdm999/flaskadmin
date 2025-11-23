from flask import Blueprint, request, jsonify
import bcrypt, logging
from db import get_db_connection

login_bp_v1 = Blueprint("login_v1", __name__)

@login_bp_v1.route("/login", methods=["POST"])
def login_v1():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT password FROM users WHERE email = %s", (email,))
    row = cur.fetchone()
    cur.close()
    conn.close()

    if row and bcrypt.checkpw(password.encode("utf-8"), row[0].encode("utf-8")):
        logging.info(f"Login v1 success: {email}")
        return jsonify({"message": "Login successful (v1)"})
    else:
        logging.warning(f"Login v1 failed: {email}")
        return jsonify({"error": "Invalid credentials"}), 401
