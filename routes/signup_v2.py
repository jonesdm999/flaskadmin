from flask import Blueprint, request, jsonify
import bcrypt, secrets, logging
from db import get_db_connection

signup_bp_v2 = Blueprint("signup_v2", __name__)

@signup_bp_v2.route("/signup", methods=["POST"])
def signup_v2():
    data = request.json
    fname = data.get("fname")
    lname = data.get("lname")
    email = data.get("email")
    password = data.get("password")
    avatar = data.get("avatar", None)

    if not fname or not lname or not email or not password:
        logging.warning("Signup v2 missing fields")
        return jsonify({"error": "Missing required fields"}), 400

    hashed_pw = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
    verification_token = secrets.token_hex(16)

    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO users (fname, lname, email, password, avatar, verification_token, verified) VALUES (%s, %s, %s, %s, %s, %s, %s)",
            (fname, lname, email, hashed_pw.decode("utf-8"), avatar, verification_token, False)
        )
        conn.commit()
        cur.close()
        conn.close()
        logging.info(f"New user signup v2: {email}, token={verification_token}")
        return jsonify({
            "message": "User created successfully (v2)! Please verify your email.",
            "verification_token": verification_token
        }), 201
    except Exception as e:
        logging.error(f"Signup v2 error: {e}")
        return jsonify({"error": str(e)}), 400
