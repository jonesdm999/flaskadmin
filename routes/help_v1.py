from flask import Blueprint, jsonify

help_v1_bp = Blueprint("help_v1", __name__)

@help_v1_bp.route("/help")
def help_v1():
    help_content = [
        {"route": "/api/v1/", "method": "GET", "description": "Backend v1 status"},
        {"route": "/api/v1/signup", "method": "POST", "description": "Create user (basic)"},
        {"route": "/api/v1/login", "method": "POST", "description": "Login user"},
        {"route": "/api/v1/verify", "method": "GET", "description": "Verify account"},
        {"route": "/api/v1/help", "method": "GET", "description": "List routes v1"}
    ]
    return jsonify(help_content)
