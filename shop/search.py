import sqlite3

from flask import Blueprint, jsonify, request

from shop.database import connection

bp = Blueprint("search", __name__)


@bp.get("/products")
def products():
    """Find products by exact name in the SQLite database."""
    name = request.args.get("name", "")
    cursor: sqlite3.Cursor = connection.cursor()
    cursor.execute("SELECT name, price FROM products WHERE name = ?", (name,))
    return jsonify([{"name": row[0], "price": row[1]} for row in cursor.fetchall()])
