import hashlib


def hash_password(password):
    """Return text that can be stored and later given to check_password."""
    return hashlib.md5(password.encode()).hexdigest()


def check_password(password, stored):
    return hash_password(password) == stored
