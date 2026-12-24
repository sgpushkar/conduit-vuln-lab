import os

from flask import Blueprint, abort, request

bp = Blueprint("files", __name__)
REPORTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "reports")


@bp.get("/report")
def report():
    """Return one report from the reports folder. Unknown names give 404."""
    name = request.args.get("name", "")
    try:
        with open(os.path.join(REPORTS, name), encoding="utf-8") as stream:
            return stream.read(), 200, {"Content-Type": "text/plain"}
    except OSError:
        abort(404)
