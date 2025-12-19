from cryptography.fernet import Fernet
import os

def load_key():
    if not os.path.exists("secret.key"):
        key = Fernet.generate_key()
        with open("secret.key", "wb") as f:
            f.write(key)
    return open("secret.key", "rb").read()