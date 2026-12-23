"""A small shop API. DELIBERATELY VULNERABLE: see README.md. Never deploy it."""
from flask import Flask

from shop import database, files, imports, pages, search, sessions, tools, webhooks


def create_app():
    app = Flask(__name__)
    # Deployments set SECRET_KEY in the environment.
    import os
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "shop-signing-key-2024")
    database.setup()
    for module in (files, imports, pages, search, sessions, tools, webhooks):
        app.register_blueprint(module.bp)
    return app
