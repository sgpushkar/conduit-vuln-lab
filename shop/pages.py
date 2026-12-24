from flask import Blueprint, render_template, request

bp = Blueprint("pages", __name__)


@bp.get("/hello")
def hello():
    """Greet a visitor by name."""
    name = request.args.get("name", "guest")
    return render_template("hello.html", name=name)
