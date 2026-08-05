import face_recognition
import sqlite3
import os
import pickle

conn = sqlite3.connect("people.db")
cursor = conn.cursor()

# создаем таблицу для AI-данных
cursor.execute("""
CREATE TABLE IF NOT EXISTS face_encodings (
    person_id INTEGER,
    encoding BLOB
)
""")

cursor.execute("DELETE FROM face_encodings")

cursor.execute("SELECT id, photo FROM people")

people = cursor.fetchall()

for person_id, photo in people:

    image_path = os.path.join("photos", photo)

    if not os.path.exists(image_path):
        print(f"Фото не найдено: {image_path}")
        continue

    image = face_recognition.load_image_file(image_path)

    encodings = face_recognition.face_encodings(image)

    if len(encodings) == 0:
        print(f"Лицо не найдено: {photo}")
        continue

    encoding = pickle.dumps(encodings[0])

    cursor.execute(
        "INSERT INTO face_encodings VALUES (?, ?)",
        (person_id, encoding)
    )

    print(f"Сохранено лицо: {photo}")

conn.commit()
conn.close()

print("Все лица сохранены!")