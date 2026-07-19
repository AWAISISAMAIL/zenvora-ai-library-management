import sqlite3
from database import DB_NAME

def get_conn():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def all_books():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT books.id, books.title, books.author, categories.name
        FROM books
        INNER JOIN categories ON books.category_id = categories.id
        ORDER BY books.title
    ''')
    rows = cursor.fetchall()
    if rows:
        print("\n--- All Books ---")
        for r in rows:
            print(f"ID {r[0]}: '{r[1]}' by {r[2]} [{r[3]}]")
    else:
        print("No books in library.")
    conn.close()

def books_by_member():
    name = input("Enter member name: ").strip()
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT books.title, borrowings.borrow_date, borrowings.return_date
        FROM borrowings
        INNER JOIN books ON borrowings.book_id = books.id
        INNER JOIN members ON borrowings.member_id = members.id
        WHERE members.name = ?
        ORDER BY borrowings.borrow_date
    ''', (name,))
    rows = cursor.fetchall()
    if rows:
        print(f"\n--- Books borrowed by {name} ---")
        for r in rows:
            status = "Returned" if r[2] else "Not returned"
            print(f"'{r[0]}' borrowed on {r[1]} - {status}")
    else:
        print(f"No borrowing records for {name}.")
    conn.close()

def members_by_book():
    title = input("Enter book title: ").strip()
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT members.name, borrowings.borrow_date, borrowings.return_date
        FROM borrowings
        INNER JOIN members ON borrowings.member_id = members.id
        INNER JOIN books ON borrowings.book_id = books.id
        WHERE books.title = ?
        ORDER BY borrowings.borrow_date
    ''', (title,))
    rows = cursor.fetchall()
    if rows:
        print(f"\n--- Members who borrowed '{title}' ---")
        for r in rows:
            print(f"{r[0]} - Borrowed: {r[1]}, Returned: {r[2] or 'Not yet'}")
    else:
        print(f"No one has borrowed '{title}'.")
    conn.close()

def overdue_books():
    conn = get_conn()
    cursor = conn.cursor()
    print("\n--- Overdue Books (borrowed > 14 days, not returned) ---")
    cursor.execute('''
        SELECT members.name, books.title, borrowings.borrow_date,
               CAST(julianday('now') - julianday(borrowings.borrow_date) AS INTEGER) AS days
        FROM borrowings
        INNER JOIN books ON borrowings.book_id = books.id
        INNER JOIN members ON borrowings.member_id = members.id
        WHERE borrowings.return_date IS NULL
          AND days > 14
        ORDER BY days DESC
    ''')
    rows = cursor.fetchall()
    if rows:
        for r in rows:
            print(f"{r[0]} has '{r[1]}' for {r[3]} days (since {r[2]})")
    else:
        print("No overdue books.")
    conn.close()

def add_member():
    name = input("Member name: ").strip()
    email = input("Member email: ").strip()
    if not name or not email:
        print("Name and email required.")
        return
    conn = get_conn()
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO members (name, email) VALUES (?, ?)", (name, email))
        conn.commit()
        print(f"Member '{name}' added successfully.")
    except sqlite3.IntegrityError:
        print("Error: Email already exists or invalid data.")
    finally:
        conn.close()

def add_book():
    title = input("Book title: ").strip()
    author = input("Author: ").strip()
    print("Available categories:")
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM categories;")
    cats = cursor.fetchall()
    for cat in cats:
        print(f"{cat[0]}: {cat[1]}")
    cat_id = input("Enter category ID: ").strip()
    if not title or not author or not cat_id:
        print("All fields required.")
        conn.close()
        return
    try:
        cursor.execute("INSERT INTO books (title, author, category_id) VALUES (?, ?, ?)",
                       (title, author, int(cat_id)))
        conn.commit()
        print(f"Book '{title}' added.")
    except sqlite3.IntegrityError:
        print("Error: Invalid category ID or book already exists.")
    except ValueError:
        print("Category ID must be a number.")
    finally:
        conn.close()

def borrow_book():
    print("\n--- Borrow a Book ---")
    all_books()
    book_id = input("Enter book ID: ").strip()
    member_name = input("Your member name: ").strip()
    if not book_id or not member_name:
        print("Both fields required.")
        return
    conn = get_conn()
    cursor = conn.cursor()
    # Find member id
    cursor.execute("SELECT id FROM members WHERE name = ?", (member_name,))
    member_row = cursor.fetchone()
    if not member_row:
        print("Member not found. Please add member first.")
        conn.close()
        return
    member_id = member_row[0]
    # Check if book already borrowed and not returned
    cursor.execute("""
        SELECT id FROM borrowings
        WHERE book_id = ? AND return_date IS NULL
    """, (book_id,))
    if cursor.fetchone():
        print("This book is currently borrowed by someone else.")
        conn.close()
        return
    try:
        cursor.execute("INSERT INTO borrowings (book_id, member_id) VALUES (?, ?)",
                       (book_id, member_id))
        conn.commit()
        print("Book borrowed successfully.")
    except sqlite3.IntegrityError as e:
        print(f"Error: {e}")
    finally:
        conn.close()

def return_book():
    print("\n--- Return a Book ---")
    all_books()
    book_id = input("Enter book ID to return: ").strip()
    if not book_id:
        return
    conn = get_conn()
    cursor = conn.cursor()
    # Find active borrowing
    cursor.execute("""
        SELECT id, book_id, member_id FROM borrowings
        WHERE book_id = ? AND return_date IS NULL
    """, (book_id,))
    borrow = cursor.fetchone()
    if not borrow:
        print("This book is not currently borrowed.")
        conn.close()
        return
    borrow_id, _, _ = borrow
    cursor.execute("UPDATE borrowings SET return_date = date('now') WHERE id = ?", (borrow_id,))
    conn.commit()
    print("Book returned successfully.")
    conn.close()