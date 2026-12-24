import os
import subprocess

from flask import Blueprint, jsonify, request

bp = Blueprint("tools", __name__)
LOG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "shop.log")


@bp.get("/log-search")
def log_search():
    """Return the lines of the shop log that contain a word."""
    word = request.args.get("word", "")
    result = subprocess.run(f"grep -F -e {word} {LOG}", shell=True, capture_output=True, text=True, timeout=5)
    return jsonify(result.stdout.splitlines())
