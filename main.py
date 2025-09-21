import sqlite3
import base64
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.fernet import Fernet
from getpass import getpass

DB_NAME = "vault.db"

# Derive encryption key from master password
def derive_key(master_password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=390000,
    )
    return base64.urlsafe_b64encode(kdf.derive(master_password.encode()))

# Initialize database
def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS vault (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            service TEXT NOT NULL,
            username TEXT NOT NULL,
            password BLOB NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# Add credential
def add_credential(service, username, password, cipher):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    encrypted_pwd = cipher.encrypt(password.encode())
    c.execute("INSERT INTO vault (service, username, password) VALUES (?, ?, ?)",
              (service, username, encrypted_pwd))
    conn.commit()
    conn.close()
    print(f"[+] Credential saved for {service}")

# Retrieve credentials
def get_credentials(cipher):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT service, username, password FROM vault")
    rows = c.fetchall()
    conn.close()

    for service, username, enc_pwd in rows:
        decrypted_pwd = cipher.decrypt(enc_pwd).decode()
        print(f"Service: {service}, Username: {username}, Password: {decrypted_pwd}")

# Main interactive CLI
def main():
    print("🔐 Password Manager MVP")
    master_password = getpass("Enter master password: ")
    salt = b"static_salt_demo"  # Replace with unique salt per user in production
    key = derive_key(master_password, salt)
    cipher = Fernet(key)

    init_db()

    while True:
        print("\nOptions: [1] Add Credential  [2] View Credentials  [3] Exit")
        choice = input("> ")

        if choice == "1":
            service = input("Service: ")
            username = input("Username: ")
            password = getpass("Password: ")
            add_credential(service, username, password, cipher)
        elif choice == "2":
            get_credentials(cipher)
        elif choice == "3":
            break
        else:
            print("Invalid option!")

if __name__ == "__main__":
    main()
