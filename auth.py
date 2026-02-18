"""Authentication module for the application."""
import hashlib
import secrets
import time
from typing import Optional


SESSION_TIMEOUT = 3600  # 1 hour
MAX_LOGIN_ATTEMPTS = 5
LOCKOUT_DURATION = 900  # 15 minutes

# In-memory session store (demo only)
_sessions: dict = {}
_login_attempts: dict = {}


def hash_password(password: str, salt: Optional[str] = None) -> tuple[str, str]:
    """Hash a password with a random salt using SHA-256."""
    if salt is None:
        salt = secrets.token_hex(16)
    hashed = hashlib.sha256(f"{salt}{password}".encode()).hexdigest()
    return hashed, salt


def verify_password(password: str, hashed: str, salt: str) -> bool:
    """Verify a password against its hash."""
    computed, _ = hash_password(password, salt)
    return computed == hashed


def create_session(user_id: str) -> str:
    """Create a new session token for a user."""
    token = secrets.token_urlsafe(32)
    _sessions[token] = {
        "user_id": user_id,
        "created_at": time.time(),
        "last_active": time.time(),
    }
    return token


def validate_session(token: str) -> Optional[str]:
    """Validate a session token. Returns user_id or None."""
    session = _sessions.get(token)
    if session is None:
        return None

    if time.time() - session["last_active"] > SESSION_TIMEOUT:
        del _sessions[token]
        return None

    session["last_active"] = time.time()
    return session["user_id"]


def check_rate_limit(username: str) -> bool:
    """Check if login attempts are within rate limits."""
    attempts = _login_attempts.get(username, [])
    recent = [t for t in attempts if time.time() - t < LOCKOUT_DURATION]
    _login_attempts[username] = recent
    return len(recent) < MAX_LOGIN_ATTEMPTS


def record_login_attempt(username: str) -> None:
    """Record a failed login attempt."""
    if username not in _login_attempts:
        _login_attempts[username] = []
    _login_attempts[username].append(time.time())


def logout(token: str) -> bool:
    """Invalidate a session token."""
    if token in _sessions:
        del _sessions[token]
        return True
    return False
