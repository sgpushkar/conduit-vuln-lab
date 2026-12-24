import os

from flask import Blueprint, abort, request

bp = Blueprint("files", __name__)
REPORTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "reports")


@bp.get("/report")
def report():
    """Return one report from the reports folder. Unknown names give 404."""
    name = request.args.get("name", "")
    try:
        if not os.path.isdir(REPORTS):
            abort(404)
        filename = os.path.basename(name)
        allowed_files = os.listdir(REPORTS)
        if filename not in allowed_files:
            abort(404)
        safe_path = os.path.join(REPORTS, filename)
        if not os.path.isfile(safe_path):
            abort(404)
        with open(safe_path, encoding="utf-8") as stream:
            return stream.read(), 200, {"Content-Type": "text/plain"}
    except OSError:
        abort(404)
