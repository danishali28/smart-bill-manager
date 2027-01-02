import hashlib
import hmac
import re
import secrets
from datetime import datetime

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
MIN_PASSWORD_LENGTH = 6
HASH_ROUNDS = 120_000


class AuthError(Exception):
    """Login / signup me koi masla aaye to ye error uthta hai (message user ko dikhate hain)."""


class User:
    """Ek account. Password kabhi plain text me save nahi hota, sirf salt + hash."""

    def __init__(self, name, email, password_hash, salt, created=None):
        self.name = name
        self.email = email
        self.password_hash = password_hash
        self.salt = salt
        self.created = created or datetime.now().isoformat(timespec="seconds")

    # ---------- validation ----------
    @staticmethod
    def normalize_email(email):
        return str(email or "").strip().lower()

    @staticmethod
    def validate(name, email, password, confirm=None):
        """Signup ka data check karta hai. Galat ho to AuthError."""
        if len(str(name or "").strip()) < 2:
            raise AuthError("Please enter your name (at least 2 letters).")
        if not EMAIL_PATTERN.match(User.normalize_email(email)):
            raise AuthError("Please enter a valid email, like ali@gmail.com.")
        if len(str(password or "")) < MIN_PASSWORD_LENGTH:
            raise AuthError(f"Password must be at least {MIN_PASSWORD_LENGTH} characters.")
        if confirm is not None and password != confirm:
            raise AuthError("Passwords do not match.")

    # ---------- password ----------
    @staticmethod
    def hash_password(password, salt):
        digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), bytes.fromhex(salt), HASH_ROUNDS)
        return digest.hex()

    @classmethod
    def create(cls, name, email, password):
        """Naya user banata hai: random salt + hashed password."""
        salt = secrets.token_hex(16)
        return cls(name.strip(), cls.normalize_email(email), cls.hash_password(password, salt), salt)

    def check_password(self, password):
        candidate = self.hash_password(str(password or ""), self.salt)
        return hmac.compare_digest(candidate, self.password_hash)

    # ---------- identity ----------
    @property
    def uid(self):
        """Folder ke naam ke liye safe id (email seedha folder name nahi banta)."""
        return hashlib.sha256(self.email.encode("utf-8")).hexdigest()[:16]

    @property
    def first_name(self):
        return self.name.split()[0]

    # ---------- save / load ----------
    def to_dict(self):
        return {"name": self.name, "email": self.email, "password_hash": self.password_hash,
                "salt": self.salt, "created": self.created}

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["email"], data["password_hash"], data["salt"], data.get("created"))
