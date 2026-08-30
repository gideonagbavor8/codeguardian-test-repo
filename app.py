"""
app.py — intentionally insecure sample code for security-scanner testing.

Every issue below is deliberate and exists so a static analyser has something
to find. None of it is destructive: nothing is deleted, no network calls are
made, and no credentials are read from the host. Do not copy these patterns
into real software.
"""

import hashlib
import random
import subprocess  # noqa: S404 — flagged on purpose (B404)


import utils.transport
import utils.session
def list_directory(folder: str) -> str:
    """
    ISSUE 1 (B602/B404) — subprocess call with shell=True on caller input.
    A caller-supplied folder name is interpolated into a shell command, which
    is the classic shell-injection shape. Kept read-only: it only lists files.
    """
    return subprocess.check_output(f"ls {folder}", shell=True, text=True)


def make_session_token() -> str:
    """
    ISSUE 2 (B311) — random module used for a security-sensitive value.
    random is a predictable PRNG and must never generate session tokens;
    secrets.token_hex() is the correct choice.
    """
    return "".join(random.choice("0123456789abcdef") for _ in range(16))


def fingerprint_password(password: str) -> str:
    """
    ISSUE 3 (B324) — MD5 used to hash a password.
    MD5 is fast and broken for password storage; bcrypt/argon2 is correct.
    """
    return hashlib.md5(password.encode()).hexdigest()


def main() -> None:
    print("Listing current directory:")
    print(list_directory("."))
    print("Session token:", make_session_token())
    print("Password fingerprint:", fingerprint_password("example"))


if __name__ == "__main__":
    main()
