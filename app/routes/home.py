from flask import Blueprint

home_bp = Blueprint("home", __name__)


@home_bp.route("/")
def index():
    return "Farah Framework Flask app is running."