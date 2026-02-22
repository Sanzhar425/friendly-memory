-- SQLite
-- 1. Пайдаланушылар кестесі
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fullname TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT DEFAULT 'student' -- студент немесе админ
);

-- 2. Категориялар кестесі (мысалы: IT, Тарих, Физика)
CREATE TABLE categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
);

-- 3. Кітаптар кестесі (Категориямен байланысқан - One-to-Many)
CREATE TABLE books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    category_id INTEGER,
    status TEXT DEFAULT 'available',
    FOREIGN KEY (category_id) REFERENCES categories(id)
);

-- 4. Жалға алу кестесі (Users пен Books арасындағы байланыс - Many-to-Many)
CREATE TABLE loans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    book_id INTEGER,
    borrow_date DATE DEFAULT CURRENT_DATE,
    return_date DATE,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (book_id) REFERENCES books(id)
);