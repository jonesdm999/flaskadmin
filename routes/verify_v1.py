from flask import Blueprint, jsonify

verify_bp_v1 = Blueprint("verify_v1", __name__)

@verify_bp_v1.route("/verify")
def verify_v1():
    return jsonify({"message": "Verification not implemented in v1"})
