import hashlib
import hmac
import os


def hash_password(password):
    """Return text that can be stored and later given to check_password using a secure hash function."""
    salt = os.urandom(16)
    pwdhash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return salt.hex() + ':' + pwdhash.hex()


def check_password(password, stored):
    try:
        salt_hex, pwdhash_hex = stored.split(':')
        salt = bytes.fromhex(salt_hex)
        stored_hash = bytes.fromhex(pwdhash_hex)
    except (ValueError, AttributeError):
        return False
    pwdhash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return hmac.compare_digest(pwdhash, stored_hash)
