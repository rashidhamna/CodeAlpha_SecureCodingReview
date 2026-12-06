# Demo only: improved login. In a real system the hash is created at sign-up
# and stored in a database, never in the source code.
import hashlib
import hmac
import os
from getpass import getpass

MAX_ATTEMPTS = 3

salt = os.urandom(16)
stored_hash = hashlib.pbkdf2_hmac("sha256", b"Str0ng!Pass#2026", salt, 100000)

attempts = 0
while attempts < MAX_ATTEMPTS:
    password = getpass("Password: ").encode()
    check = hashlib.pbkdf2_hmac("sha256", password, salt, 100000)
    if hmac.compare_digest(check, stored_hash):
        print("Login successful")
        break
    attempts += 1
    print("Wrong password")
else:
    print("Account locked")
