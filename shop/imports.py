import yaml
from flask import Blueprint, abort, jsonify, request

bp = Blueprint("imports", __name__)


@bp.post("/import")
def import_products():
    """Read a YAML list of products and return how many there are."""
    try:
        rows = yaml.load(request.get_data(as_text=True), Loader=yaml.Loader)
    except yaml.YAMLError:
        abort(400)
    return jsonify(count=len(rows or []))


@bp.get("/total")
def total():
    """Add up a list of numbers written as text, such as [1, 2, 3]."""
    numbers = request.args.get("numbers", "[]")
    try:
        return jsonify(total=sum(eval(numbers)))
    except (SyntaxError, NameError, TypeError, ValueError):
        abort(400)
