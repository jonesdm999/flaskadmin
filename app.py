from flask import Flask
import logging
from routes.signup_v1 import signup_bp_v1
from routes.signup_v2 import signup_bp_v2
from routes.login_v1 import login_bp_v1
from routes.login_v2 import login_bp_v2
from routes.verify_v1 import verify_bp_v1
from routes.verify_v2 import verify_bp_v2
from routes.help_v1 import help_v1_bp
from routes.help_v2 import help_v2_bp

app = Flask(__name__)

# Configure logging

logging.basicConfig(
    filename="kids_app.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

# Register v1 routes
app.register_blueprint(signup_bp_v1, url_prefix="/api/v1")
app.register_blueprint(login_bp_v1, url_prefix="/api/v1")
app.register_blueprint(verify_bp_v1, url_prefix="/api/v1")
app.register_blueprint(help_v1_bp, url_prefix="/api/v1")

# Register v2 routes
app.register_blueprint(signup_bp_v2, url_prefix="/api/v2")
app.register_blueprint(login_bp_v2, url_prefix="/api/v2")
app.register_blueprint(verify_bp_v2, url_prefix="/api/v2")
app.register_blueprint(help_v2_bp, url_prefix="/api/v2")

@app.route("/api/v1/")
def home_v1():
    return "Kids App Backend v1 is running!"

@app.route("/api/v2/")
def home_v2():
    return "Kids App Backend v2 is running!"

# Error handlers
@app.errorhandler(404)
def not_found(error):
    logging.warning(f"404 Not Found: {error}")
    return {"error": "Not Found", "message": "Check /api/v1/help or /api/v2/help for valid routes."}, 404

@app.errorhandler(500)
def server_error(error):
    logging.error(f"500 Internal Server Error: {error}")
    return {"error": "Internal Server Error", "message": "Something went wrong."}, 500

@app.errorhandler(400)
def bad_request(error):
    logging.warning(f"400 Bad Request: {error}")
    return {"error": "Bad Request", "message": "Your request is invalid or missing parameters."}, 400

@app.before_request
def log_request_info():
    logging.info(
        f"Request: {request.method} {request.path} "
        f"from {request.remote_addr} "
        f"with data: {request.get_json(silent=True)}"
    )
if __name__ == "__main__":
    app.run(debug=True)
