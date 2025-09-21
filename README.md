# Password Manager (MVP)

## Overview
A simple password manager using Python, SQLite, and the cryptography library.
- Master password → Derives encryption key with PBKDF2.
- Stores credentials in an encrypted SQLite database.
- CLI interface to add and view credentials.

## Usage
1. Install requirements:
   pip install -r requirements.txt

2. Run the program:
   python main.py

3. Follow the menu to add or view credentials.

## Files
- main.py → Core script with encryption & DB functions.
- vault.db → SQLite database (auto-created on first run).
- requirements.txt → Python dependencies.

## Next Steps
- Replace static salt with a unique per-user salt.
- Add stronger authentication for master password.
- Build a GUI with Tkinter for better usability.
