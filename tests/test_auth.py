import json
import os
import tempfile
import unittest

from models.user import AuthError, User
from storage.auth import AuthManager, MAX_FAILED_ATTEMPTS


class AuthTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.auth = AuthManager(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def signup(self, email="ali@gmail.com", password="secret1"):
        return self.auth.signup("Ali Khan", email, password, password)

    def test_signup_then_token_gives_user(self):
        token = self.signup()
        user = self.auth.user_from_token(token)
        self.assertEqual(user.name, "Ali Khan")
        self.assertEqual(user.first_name, "Ali")

    def test_password_is_not_saved_as_plain_text(self):
        self.signup(password="secret1")
        with open(self.auth.users_path) as f:
            text = f.read()
        self.assertNotIn("secret1", text)
        self.assertIn("password_hash", text)

    def test_login_ok_and_wrong_password(self):
        self.signup()
        self.assertTrue(self.auth.login("ALI@gmail.com ", "secret1"))       # email case/space ignore
        with self.assertRaises(AuthError):
            self.auth.login("ali@gmail.com", "wrong-pass")

    def test_unknown_email_gives_same_message(self):
        self.signup()
        with self.assertRaises(AuthError) as a:
            self.auth.login("nobody@gmail.com", "secret1")
        with self.assertRaises(AuthError) as b:
            self.auth.login("ali@gmail.com", "bad-pass")
        self.assertEqual(str(a.exception), str(b.exception))

    def test_duplicate_email_rejected(self):
        self.signup()
        with self.assertRaises(AuthError):
            self.signup("Ali@Gmail.com")

    def test_validation_rules(self):
        bad = [("A", "a@b.com", "secret1", "secret1"), ("Ali", "not-an-email", "secret1", "secret1"),
               ("Ali", "a@b.com", "123", "123"), ("Ali", "a@b.com", "secret1", "different")]
        for name, email, pw, confirm in bad:
            with self.assertRaises(AuthError):
                self.auth.signup(name, email, pw, confirm)

    def test_logout_kills_token(self):
        token = self.signup()
        self.auth.logout(token)
        self.assertIsNone(self.auth.user_from_token(token))

    def test_bad_or_empty_token(self):
        self.assertIsNone(self.auth.user_from_token(None))
        self.assertIsNone(self.auth.user_from_token("abc"))

    def test_expired_session_rejected(self):
        token = self.signup()
        with open(self.auth.sessions_path) as f:
            sessions = json.load(f)
        sessions[token]["expires"] = "2000-01-01T00:00:00"
        with open(self.auth.sessions_path, "w") as f:
            json.dump(sessions, f)
        self.assertIsNone(self.auth.user_from_token(token))

    def test_lockout_after_many_failures(self):
        self.signup()
        for _ in range(MAX_FAILED_ATTEMPTS):
            with self.assertRaises(AuthError):
                self.auth.login("ali@gmail.com", "nope-nope")
        with self.assertRaises(AuthError) as ctx:
            self.auth.login("ali@gmail.com", "secret1")                      # sahi password bhi ab band
        self.assertIn("minute", str(ctx.exception))

    def test_each_user_gets_own_data_folder(self):
        self.signup("a@x.com")
        self.signup("b@x.com")
        a = self.auth.user_from_token(self.auth.login("a@x.com", "secret1"))
        b = self.auth.user_from_token(self.auth.login("b@x.com", "secret1"))
        self.assertNotEqual(a.uid, b.uid)
        fm_a, fm_b = self.auth.file_manager_for(a), self.auth.file_manager_for(b)
        self.assertNotEqual(os.path.dirname(fm_a.filepath), os.path.dirname(fm_b.filepath))
        fm_a.save_wallet(fm_a.load_wallet())
        self.assertTrue(os.path.exists(fm_a.wallet_path))
        self.assertFalse(os.path.exists(fm_b.wallet_path))

    def test_demo_has_sample_data_and_is_separate(self):
        a = self.auth.user_from_token(self.auth.start_demo())
        b = self.auth.user_from_token(self.auth.start_demo())
        self.assertNotEqual(a.email, b.email)
        fm = self.auth.file_manager_for(a)
        self.assertEqual(len(fm.load()), 7)
        self.assertEqual(fm.load_wallet().get_balance(), 25000)

    def test_demo_password_is_not_guessable(self):
        user = self.auth.user_from_token(self.auth.start_demo())
        with self.assertRaises(AuthError):
            self.auth.login(user.email, "demo")

    def test_old_demo_accounts_are_removed(self):
        user = self.auth.user_from_token(self.auth.start_demo())
        folder = os.path.dirname(self.auth.file_manager_for(user).filepath)
        with open(self.auth.users_path) as f:
            raw = json.load(f)
        raw[user.email]["created"] = "2000-01-01T00:00:00"
        with open(self.auth.users_path, "w") as f:
            json.dump(raw, f)
        self.auth.start_demo()
        self.assertFalse(os.path.exists(folder))
        with open(self.auth.users_path) as f:
            self.assertNotIn(user.email, json.load(f))

    def test_change_password(self):
        token = self.signup()
        user = self.auth.user_from_token(token)
        other = self.auth.login("ali@gmail.com", "secret1")                 # doosra device
        with self.assertRaises(AuthError):
            self.auth.change_password(user, "wrong", "newpass1")
        with self.assertRaises(AuthError):
            self.auth.change_password(user, "secret1", "secret1")
        with self.assertRaises(AuthError):
            self.auth.change_password(user, "secret1", "123")
        self.auth.change_password(user, "secret1", "newpass1", keep_token=token)
        self.assertTrue(self.auth.login("ali@gmail.com", "newpass1"))
        with self.assertRaises(AuthError):
            self.auth.login("ali@gmail.com", "secret1")
        self.assertIsNotNone(self.auth.user_from_token(token))              # yeh device login rehta hai
        self.assertIsNone(self.auth.user_from_token(other))                 # doosra device logout

    def test_rename(self):
        token = self.signup()
        user = self.auth.user_from_token(token)
        with self.assertRaises(AuthError):
            self.auth.rename(user, " A ")
        self.auth.rename(user, "Ali Raza")
        self.assertEqual(self.auth.user_from_token(token).name, "Ali Raza")

    def test_is_demo(self):
        demo = self.auth.user_from_token(self.auth.start_demo())
        real = self.auth.user_from_token(self.signup())
        self.assertTrue(self.auth.is_demo(demo))
        self.assertFalse(self.auth.is_demo(real))

    def test_user_round_trip(self):
        user = User.create("Ali Khan", "Ali@Gmail.com", "secret1")
        again = User.from_dict(user.to_dict())
        self.assertTrue(again.check_password("secret1"))
        self.assertFalse(again.check_password("secret2"))
        self.assertEqual(again.email, "ali@gmail.com")


if __name__ == "__main__":
    unittest.main()
