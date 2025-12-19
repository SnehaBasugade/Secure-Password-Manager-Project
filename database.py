import sqlite3

def create_db():
    conn = sqlite3.connect("passwords.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS passwords (
        website TEXT,
        username TEXT,
        password BLOB
    )""")
    conn.commit()
    conn.close()

def add_password(site, user, pwd):
    conn = sqlite3.connect("passwords.db")
    c = conn.cursor()
    c.execute("INSERT INTO passwords VALUES (?, ?, ?)", (site, user, pwd))
    conn.commit()
    conn.close()

def get_all_passwords():
    conn = sqlite3.connect("passwords.db")
    c = conn.cursor()
    c.execute("SELECT * FROM passwords")
    data = c.fetchall()
    conn.close()
    return data