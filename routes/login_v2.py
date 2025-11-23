from flask import Blueprint, request, jsonify
import bcrypt, jwt, datetime, logging
from db import get_db_connection

login_bp_v2 = Blueprint("login_v2", __name__)
SECRET_KEY = "supersecret"  # replace with env variable in production

@login_bp_v2.route("/login", methods=["POST"])
def login_v2():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT password, verified FROM users WHERE email = %s", (email,))
    row = cur.fetchone()
    cur.close()
    conn.close()

    if row and row[1] and bcrypt.checkpw(password.encode("utf-8"), row[0].encode("utf-8")):
        token = jwt.encode(
            {"email": email, "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)},
            SECRET_KEY,
            algorithm="HS256"
        )
        logging.info(f"Login v2 success: {email}")
        return jsonify({"message": "Login successful (v2)", "token": token})
    else:
        logging.warning(f"Login v2 failed: {email}")
        return jsonify({"error": "Invalid credentials or account not verified"}), 401
