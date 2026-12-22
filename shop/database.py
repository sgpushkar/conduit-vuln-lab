"""One shared in-memory database, refilled whenever an app is created."""
import sqlite3

connection = sqlite3.connect(":memory:", check_same_thread=False)


def setup():
    connection.executescript("""
        DROP TABLE IF EXISTS products;
        DROP TABLE IF EXISTS customers;
        CREATE TABLE products (name TEXT, price INTEGER);
        CREATE TABLE customers (name TEXT, email TEXT);
        INSERT INTO products VALUES ('lamp', 30), ('desk', 200);
        INSERT INTO customers VALUES ('alice', 'alice@example.com');
    """)
