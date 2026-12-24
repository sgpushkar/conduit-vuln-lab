import os
import subprocess

from flask import Blueprint, jsonify, request

bp = Blueprint("tools", __name__)
LOG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "shop.log")


@bp.get("/log-search")
def log_search():
    """Return the lines of the shop log that contain a word."""
    word = request.args.get("word", "")
    if not word:
        return jsonify([])
    try:
        with open(LOG, "r", encoding="utf-8") as f:
            matching_lines = [line.rstrip("\n") for line in f if word in line]
        return jsonify(matching_lines)
    except FileNotFoundError:
        return jsonify([])
