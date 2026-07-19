import sqlite3

# Membuat koneksi ke database
conn = sqlite3.connect("database.db")

# Membuat cursor
cursor = conn.cursor()

# Membuat tabel users
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
)
""")

# Menambahkan akun admin jika belum ada
cursor.execute("SELECT * FROM users WHERE username = ?", ("admin",))

user = cursor.fetchone()

if user is None:
    cursor.execute(
        "INSERT INTO users(username,password) VALUES(?,?)",
        ("admin", "admin123")
    )

conn.commit()
conn.close()

print("Database berhasil dibuat!")