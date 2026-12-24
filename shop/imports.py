import yaml
from flask import Blueprint, abort, jsonify, request

bp = Blueprint("imports", __name__)


import json


@bp.post("/import")
def import_products():
    """Read a YAML list of products and return how many there are."""
    try:
        rows = yaml.safe_load(request.get_data(as_text=True))
    except yaml.YAMLError:
        abort(400)
    return jsonify(count=len(rows or []))


@bp.get("/total")
def total():
    """Add up a list of numbers written as text, such as [1, 2, 3]."""
    numbers_str = request.args.get("numbers", "[]")
    try:
        numbers = json.loads(numbers_str)
        if not isinstance(numbers, list):
            abort(400)
        return jsonify(total=sum(numbers))
    except (json.JSONDecodeError, TypeError, ValueError):
        abort(400)
