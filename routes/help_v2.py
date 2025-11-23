from flask import Blueprint, jsonify

help_v2_bp = Blueprint("help_v2", __name__)

@help_v2_bp.route("/help")
def help_v2():
    help_content = [
        {"route": "/api/v2/", "method": "GET", "description": "Backend v2 status"},
        {"route": "/api/v2/signup", "method": "POST", "description": "Create user (with email verification)"},
        {"route": "/api/v2/login", "method": "POST", "description": "Login user (JWT tokens, requires verified account)"},
        {"route": "/api/v2/verify", "method": "GET", "description": "Verify account via token"},
        {"route": "/api/v2/help", "method": "GET", "description": "List routes v2 with extra details"}
    ]
    return jsonify(help_content)
