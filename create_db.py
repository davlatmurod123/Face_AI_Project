import sqlite3

conn = sqlite3.connect("people.db")
cursor = conn.cursor()


# Таблица людей
cursor.execute("""
CREATE TABLE IF NOT EXISTS people (
    id INTEGER PRIMARY KEY,
    name TEXT,
    surname TEXT,
    age INTEGER
)
""")


# Таблица лицевых кодов
cursor.execute("""
CREATE TABLE IF NOT EXISTS face_encodings (
    id INTEGER PRIMARY KEY,
    person_id INTEGER,
    encoding BLOB,
    FOREIGN KEY(person_id) REFERENCES people(id)
)
""")


# Добавляем людей
people = [
    (1, "dima", "dimka", 18),
    (2, "ali", "ahmed", 22),
    (3, "John", "Smith", 30),
    (4, "Michael", "Brown", 25),
    (5, "Alex", "Johnson", 28),
    (6, "David", "Wilson", 35),
    (7, "Daniel", "Taylor", 40),
    (8, "Robert", "Anderson", 31),
    (9, "James", "Thomas", 27),
    (10, "William", "Jackson", 45)
]


cursor.executemany("""
INSERT OR IGNORE INTO people
(id, name, surname, age)
VALUES (?, ?, ?, ?)
""", people)


conn.commit()
conn.close()

print("База создана!")