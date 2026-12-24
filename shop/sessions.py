import base64
import json

from flask import Blueprint, abort, jsonify, request

bp = Blueprint("sessions", __name__)


def save_basket(basket):
    """Turn a basket (a plain dict) into text for a cookie."""
    return base64.urlsafe_b64encode(json.dumps(basket).encode("utf-8")).decode()


def load_basket(text):
    """Read back what save_basket produced."""
    return json.loads(base64.urlsafe_b64decode(text).decode("utf-8"))


@bp.get("/basket")
def basket():
    try:
        return jsonify(load_basket(request.cookies.get("basket", "")))
    except Exception:
        abort(400)
