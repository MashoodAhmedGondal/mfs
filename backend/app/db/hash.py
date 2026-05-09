# backend/app/db/hash.py
from pwdlib import PasswordHash

# Initialize password hasher with recommended settings (Argon2)
password_hash = PasswordHash.recommended()

# Dummy hash for timing-attack protection
# This ensures equal response time whether username exists or not
DUMMY_HASH = password_hash.hash("dummypassword")


class Hash:
    """Password hashing utilities using pwdlib with Argon2"""

    @staticmethod
    def hash(password: str) -> str:
        """Hash a password using Argon2"""
        return password_hash.hash(password)

    @staticmethod
    def verify(hashed_password: str, plain_password: str) -> bool:
        """Verify a password against its hash"""
        return password_hash.verify(plain_password, hashed_password)