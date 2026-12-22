import base64
import pickle

from flask import Blueprint, abort, jsonify, request

bp = Blueprint("sessions", __name__)


def save_basket(basket):
    """Turn a basket (a plain dict) into text for a cookie."""
    return base64.urlsafe_b64encode(pickle.dumps(basket)).decode()


def load_basket(text):
    """Read back what save_basket produced."""
    return pickle.loads(base64.urlsafe_b64decode(text))


@bp.get("/basket")
def basket():
    try:
        return jsonify(load_basket(request.cookies.get("basket", "")))
    except Exception:
        abort(400)
