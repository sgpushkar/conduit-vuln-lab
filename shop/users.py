import hashlib
import hmac
import os


def hash_password(password):
    """Return text that can be stored and later given to check_password."""
    salt = os.urandom(16)
    pwdhash = hashlib.scrypt(password.encode('utf-8'), salt=salt, n=16384, r=8, p=1)
    return salt.hex() + '$' + pwdhash.hex()


def check_password(password, stored):
    try:
        salt_hex, pwdhash_hex = stored.split('$')
        salt = bytes.fromhex(salt_hex)
        stored_pwdhash = bytes.fromhex(pwdhash_hex)
        pwdhash = hashlib.scrypt(password.encode('utf-8'), salt=salt, n=16384, r=8, p=1)
        return hmac.compare_digest(pwdhash, stored_pwdhash)
    except (ValueError, AttributeError):
        return False
