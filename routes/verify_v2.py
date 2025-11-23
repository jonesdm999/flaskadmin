from flask import Blueprint, request
import jwt, logging
from db import get_db_connection

verify_bp_v2 = Blueprint("verify_v2", __name__)
SECRET_KEY = "supersecret"

@verify_bp_v2.route("/verify")
def verify_v2():
    token = request.args.get("token")
    try:
        decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        email = decoded["email"]

        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("UPDATE users SET verified = TRUE WHERE email = %s", (email,))
        conn.commit()
        cur.close()
        conn.close()

        logging.info(f"User verified v2: {email}")
        return "Your account has been verified! You can now log in."
    except Exception as e:
        logging.error(f"Verification v2 failed: {e}")
        return f"Verification failed: {str(e)}"
