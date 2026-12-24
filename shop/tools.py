import os
import subprocess

from flask import Blueprint, jsonify, request

bp = Blueprint("tools", __name__)
LOG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "shop.log")


@bp.get("/log-search")
def log_search():
    """Return the lines of the shop log that contain a word."""
    word = request.args.get("word", "")
    matching_lines = []
    if os.path.exists(LOG) and word:
        with open(LOG, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                if word in line:
                    matching_lines.append(line.rstrip("\r\n"))
    return jsonify(matching_lines)
