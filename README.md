# 📚 Zenvora AI Library Management System

A console-based Library Management System built with Python and SQLite.

This project demonstrates database design, SQL relationships, CRUD operations, data validation, and library book management workflows using a real relational database.

---

# 🚀 Features

## 📖 Book Management

- View all books
- Add new books
- Organize books by category
- Store author information

---

## 👤 Member Management

- Register new library members
- Store member details
- Prevent duplicate email registrations

---

## 🔄 Borrow & Return System

- Borrow books
- Return books
- Prevent borrowing already issued books
- Track active borrowings

---

## 🔍 Search Features

### Find Books Borrowed By A Member

Search using member name and view all borrowed books.

### Find Members Who Borrowed A Book

Search using book title and view borrowing history.

---

## ⏰ Overdue Book Tracking

Automatically detects books that:

- Have not been returned
- Were borrowed more than 14 days ago

Useful for library administration.

---

## 🗄️ SQLite Database Integration

Uses SQLite as the backend database.

Tables:

- Categories
- Books
- Members
- Borrowings

Relationships are maintained using Foreign Keys.

---

# 🛠️ Technologies Used

- Python 3
- SQLite3
- SQL
- Relational Database Design

---

# 📂 Project Structure

```text
zenvora-library/
│
├── database.py
├── queries.py
├── main.py
├── .gitignore
├── README.md
```

---

# 🗃️ Database Schema

## Categories

```sql
CREATE TABLE categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);
```

## Books

```sql
CREATE TABLE books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    category_id INTEGER NOT NULL,
    FOREIGN KEY(category_id) REFERENCES categories(id)
);
```

## Members

```sql
CREATE TABLE members (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    join_date TEXT NOT NULL
);
```

## Borrowings

```sql
CREATE TABLE borrowings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id INTEGER NOT NULL,
    member_id INTEGER NOT NULL,
    borrow_date TEXT NOT NULL,
    return_date TEXT,
    FOREIGN KEY(book_id) REFERENCES books(id),
    FOREIGN KEY(member_id) REFERENCES members(id)
);
```

---

# 📦 Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/zenvora-library.git
```

Move into the project folder:

```bash
cd zenvora-library
```

Run the application:

```bash
python main.py
```

---

# ▶️ Application Menu

```text
==================================================
       ZENVORA AI LIBRARY MANAGEMENT
==================================================
1. View all books
2. Find books by a member
3. Find members who borrowed a book
4. Show overdue books
5. Add new member
6. Add new book
7. Borrow a book
8. Return a book
9. Exit
==================================================
```

---

# 📊 Sample Data Included

The application automatically loads sample data on first run.

### Categories

- Fiction
- Science
- History
- Technology

### Books

- The Great Gatsby
- A Brief History of Time
- Sapiens
- Clean Code
- To Kill a Mockingbird
- The Selfish Gene

### Members

- Ali
- Sara
- Bilal
- Ayesha

---

# 🧠 Concepts Demonstrated

This project demonstrates:

- Object-Oriented Thinking
- SQL Queries
- CRUD Operations
- Foreign Keys
- INNER JOIN
- Database Relationships
- Data Validation
- Exception Handling
- Library Management Logic
- SQLite Integration

---

# 🎯 Learning Outcomes

By building this project, I practiced:

- Designing relational databases
- Writing SQL joins
- Managing database relationships
- Building real-world CRUD applications
- Working with SQLite in Python
- Implementing borrowing and return workflows

---

# 🔮 Future Improvements

Possible future upgrades:

- User Authentication
- Admin Dashboard
- Book Availability Status
- Fine Calculation System
- Search By Category
- Pagination
- FastAPI REST API Version
- PostgreSQL Migration
- Docker Deployment

---

# 👨‍💻 Author

**Awais**

BS Computer Science Student  
AI Engineering Learner  
Python Developer

---

# 📄 License

This project is open-source and intended for educational and learning purposes.