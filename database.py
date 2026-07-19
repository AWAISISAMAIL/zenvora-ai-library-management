import sqlite3

DB_NAME = 'zenvora_library.db'

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            category_id INTEGER NOT NULL,
            FOREIGN KEY(category_id) REFERENCES categories(id)
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            join_date TEXT NOT NULL DEFAULT (date('now'))
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS borrowings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id INTEGER NOT NULL,
            member_id INTEGER NOT NULL,
            borrow_date TEXT NOT NULL DEFAULT (date('now')),
            return_date TEXT,
            FOREIGN KEY(book_id) REFERENCES books(id),
            FOREIGN KEY(member_id) REFERENCES members(id)
        )
    ''')
    conn.commit()
    conn.close()

def seed_sample_data():
    """Insert sample data only if database is empty (no categories)."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM categories;")
    count = cursor.fetchone()[0]
    if count == 0:
        # Categories
        categories = [
            ('Fiction',),
            ('Science',),
            ('History',),
            ('Technology',)
        ]
        cursor.executemany("INSERT INTO categories (name) VALUES (?)", categories)

        # Books
        books = [
            ('The Great Gatsby', 'F. Scott Fitzgerald', 1),
            ('A Brief History of Time', 'Stephen Hawking', 2),
            ('Sapiens', 'Yuval Noah Harari', 3),
            ('Clean Code', 'Robert C. Martin', 4),
            ('To Kill a Mockingbird', 'Harper Lee', 1),
            ('The Selfish Gene', 'Richard Dawkins', 2)
        ]
        cursor.executemany("INSERT INTO books (title, author, category_id) VALUES (?, ?, ?)", books)

        # Members
        members = [
            ('Ali', 'ali@example.com'),
            ('Sara', 'sara@example.com'),
            ('Bilal', 'bilal@example.com'),
            ('Ayesha', 'ayesha@example.com')
        ]
        cursor.executemany("INSERT INTO members (name, email) VALUES (?, ?)", members)

        # Borrowings (sample)
        borrowings = [
            (1, 1, '2025-05-01', '2025-05-10'),
            (2, 2, '2025-05-02', None),
            (3, 1, '2025-05-05', None),
            (4, 3, '2025-05-08', '2025-05-15'),
            (5, 4, '2025-05-12', None),
            (6, 1, '2025-05-15', None)
        ]
        cursor.executemany("INSERT INTO borrowings (book_id, member_id, borrow_date, return_date) VALUES (?, ?, ?, ?)", borrowings)

        conn.commit()
        print("Sample data loaded.")
    else:
        print("Database already contains data; skipping sample data.")
    conn.close()

def initialize_database():
    create_tables()
    seed_sample_data()