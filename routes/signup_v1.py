from flask import Blueprint, request, jsonify
import bcrypt
import logging
from db import get_db_connection

signup_bp_v1 = Blueprint("signup_v1", __name__)

@signup_bp_v1.route("/signup", methods=["POST"])
def signup_v1():
    data = request.json
    fname = data.get("fname")
    lname = data.get("lname")
    email = data.get("email")
    password = data.get("password")
    avatar = data.get("avatar", None)

    if not fname or not lname or not email or not password:
        logging.warning("Signup v1 missing fields")
        return jsonify({"error": "Missing required fields"}), 400

    hashed_pw = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())

    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO users (fname, lname, email, password, avatar) VALUES (%s, %s, %s, %s, %s)",
            (fname, lname, email, hashed_pw.decode("utf-8"), avatar)
        )
        conn.commit()
        cur.close()
        conn.close()
        logging.info(f"New user signup v1: {email}")
        return jsonify({"message": "User created successfully (v1)!"}), 201
    except Exception as e:
        logging.error(f"Signup v1 error: {e}")
        return jsonify({"error": str(e)}), 400
