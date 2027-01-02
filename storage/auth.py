import json
import os
import secrets
import shutil
from datetime import datetime, timedelta

from models.user import AuthError, User
from storage.demo import seed_demo
from storage.file_manager import FileManager

SESSION_DAYS = 7
DEMO_DOMAIN = "@demo.local"
DEMO_KEEP_HOURS = 24
MAX_FAILED_ATTEMPTS = 5
LOCK_MINUTES = 5


class AuthManager:
    """Users aur login sessions ko JSON files me sambhalta hai."""

    def __init__(self, folder="data"):
        self.folder = folder
        self.users_path = os.path.join(folder, "users.json")
        self.sessions_path = os.path.join(folder, "sessions.json")
        self.attempts_path = os.path.join(folder, "attempts.json")

    # ---------- low level ----------
    def _read(self, path):
        try:
            with open(path, "r") as f:
                data = json.load(f)
            return data if isinstance(data, dict) else {}
        except (OSError, json.JSONDecodeError):
            return {}

    def _write(self, path, data):
        os.makedirs(self.folder, exist_ok=True)
        tmp = path + ".tmp"
        with open(tmp, "w") as f:
            json.dump(data, f, indent=2)
        os.replace(tmp, path)          # aadhi likhi file kabhi nazar nahi aati

    def _users(self):
        users = {}
        for email, raw in self._read(self.users_path).items():
            try:
                users[email] = User.from_dict(raw)
            except (KeyError, TypeError):
                continue
        return users

    # ---------- signup / login ----------
    def signup(self, name, email, password, confirm):
        User.validate(name, email, password, confirm)
        users = self._users()
        key = User.normalize_email(email)
        if key in users:
            raise AuthError("An account with this email already exists. Please log in.")
        user = User.create(name, email, password)
        raw = self._read(self.users_path)
        raw[key] = user.to_dict()
        self._write(self.users_path, raw)
        return self.start_session(user)

    def login(self, email, password):
        key = User.normalize_email(email)
        self._check_lock(key)
        user = self._users().get(key)
        if user is None or not user.check_password(password):
            self._record_failure(key)
            raise AuthError("Incorrect email or password.")
        self._clear_failures(key)
        return self.start_session(user)

    # ---------- profile ----------
    def rename(self, user, new_name):
        if len(str(new_name or "").strip()) < 2:
            raise AuthError("Please enter your name (at least 2 letters).")
        user.name = new_name.strip()
        self._save_user(user)

    def change_password(self, user, current, new, keep_token=None):
        if not user.check_password(current):
            raise AuthError("Your current password is incorrect.")
        if new == current:
            raise AuthError("New password must be different from the current one.")
        User.validate(user.name, user.email, new)
        user.salt = secrets.token_hex(16)
        user.password_hash = User.hash_password(new, user.salt)
        self._save_user(user)
        sessions = self._live_sessions()            # baqi devices logout ho jate hain, yeh wala nahi
        kept = {t: s for t, s in sessions.items() if s["email"] != user.email or t == keep_token}
        self._write(self.sessions_path, kept)

    def _save_user(self, user):
        raw = self._read(self.users_path)
        raw[user.email] = user.to_dict()
        self._write(self.users_path, raw)

    def is_demo(self, user):
        return user.email.endswith(DEMO_DOMAIN)

    # ---------- demo mode ----------
    def start_demo(self):
        """Har demo ka apna naya account banta hai (sample data ke saath), purane demo accounts saaf ho jate hain."""
        self._purge_old_demos()
        user = User.create("Demo User", f"demo-{secrets.token_hex(4)}{DEMO_DOMAIN}", secrets.token_urlsafe(16))
        raw = self._read(self.users_path)
        raw[user.email] = user.to_dict()
        self._write(self.users_path, raw)
        seed_demo(self.file_manager_for(user))
        return self.start_session(user)

    def _purge_old_demos(self):
        cutoff = (datetime.now() - timedelta(hours=DEMO_KEEP_HOURS)).isoformat(timespec="seconds")
        raw = self._read(self.users_path)
        old = [e for e, u in raw.items()
               if e.endswith(DEMO_DOMAIN) and isinstance(u, dict) and u.get("created", "") < cutoff]
        for email in old:
            user = User.from_dict(raw.pop(email))
            shutil.rmtree(os.path.join(self.folder, "users", user.uid), ignore_errors=True)
        if old:
            self._write(self.users_path, raw)

    # ---------- sessions ----------
    def start_session(self, user):
        token = secrets.token_urlsafe(24)
        sessions = self._live_sessions()
        sessions[token] = {"email": user.email,
                           "expires": (datetime.now() + timedelta(days=SESSION_DAYS)).isoformat(timespec="seconds")}
        self._write(self.sessions_path, sessions)
        return token

    def _live_sessions(self):
        now = datetime.now().isoformat(timespec="seconds")
        return {t: s for t, s in self._read(self.sessions_path).items()
                if isinstance(s, dict) and s.get("expires", "") > now}

    def user_from_token(self, token):
        """Token sahi aur expire nahi hua to User, warna None."""
        if not token:
            return None
        session = self._live_sessions().get(str(token))
        if session is None:
            return None
        return self._users().get(session["email"])

    def logout(self, token):
        sessions = self._live_sessions()
        if sessions.pop(str(token), None) is not None:
            self._write(self.sessions_path, sessions)

    # ---------- brute-force se bachao ----------
    def _check_lock(self, key):
        info = self._read(self.attempts_path).get(key)
        if info and info.get("count", 0) >= MAX_FAILED_ATTEMPTS:
            until = info.get("until", "")
            if until > datetime.now().isoformat(timespec="seconds"):
                raise AuthError(f"Too many attempts. Please try again in {LOCK_MINUTES} minutes.")

    def _record_failure(self, key):
        attempts = self._read(self.attempts_path)
        info = attempts.get(key, {})
        count = info.get("count", 0) + 1
        until = (datetime.now() + timedelta(minutes=LOCK_MINUTES)).isoformat(timespec="seconds")
        attempts[key] = {"count": count, "until": until}
        self._write(self.attempts_path, attempts)

    def _clear_failures(self, key):
        attempts = self._read(self.attempts_path)
        if attempts.pop(key, None) is not None:
            self._write(self.attempts_path, attempts)

    # ---------- har user ka alag data ----------
    def file_manager_for(self, user):
        folder = os.path.join(self.folder, "users", user.uid)
        return FileManager(os.path.join(folder, "expenses.json"), os.path.join(folder, "wallet.json"))
