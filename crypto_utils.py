from cryptography.fernet import Fernet
from config import load_key

key = load_key()
cipher = Fernet(key)

def encrypt_password(password):
    return cipher.encrypt(password.encode())

def decrypt_password(enc_password):
    return cipher.decrypt(enc_password).decode()