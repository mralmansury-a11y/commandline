"""
Utility helper functions: validation and small pure-function helpers.
"""
import re

USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,20}$")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def is_valid_username(username):
    return bool(username) and bool(USERNAME_RE.match(username))


def is_valid_email(email):
    return bool(email) and bool(EMAIL_RE.match(email))


def password_strength_errors(password, min_length=8):
    """Return a list of human readable validation errors, empty if the password is valid."""
    errors = []
    if not password or len(password) < min_length:
        errors.append(f"Password must be at least {min_length} characters long.")
    if not re.search(r"[A-Z]", password or ""):
        errors.append("Password must contain at least one uppercase letter.")
    if not re.search(r"[a-z]", password or ""):
        errors.append("Password must contain at least one lowercase letter.")
    if not re.search(r"[0-9]", password or ""):
        errors.append("Password must contain at least one digit.")
    return errors


def safe_int(value, default=0):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def safe_float(value, default=0.0):
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def clamp(value, low, high):
    return max(low, min(high, value))
