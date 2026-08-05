import cv2
import face_recognition
import sqlite3
import pickle
import serial
import time


# =========================
# Arduino
# =========================

arduino = serial.Serial("COM3", 9600)

time.sleep(2)

print("Ожидание человека...")


# =========================
# Загружаем лица из базы
# =========================

conn = sqlite3.connect("people.db")
cursor = conn.cursor()

cursor.execute("""
SELECT people.name,
       people.surname,
       people.age,
       face_encodings.encoding
FROM people
JOIN face_encodings
ON people.id = face_encodings.person_id
""")

data = cursor.fetchall()

known_encodings = []
known_names = []

for name, surname, age, encoding in data:
    known_encodings.append(
        pickle.loads(encoding)
    )

    known_names.append(
        f"{name} {surname}, {age} лет"
    )

conn.close()

print("Загружено лиц:", len(known_encodings))


# =========================
# Ждём датчик
# =========================

while True:

    signal = arduino.readline().decode().strip()

    if signal == "PERSON_DETECTED":

        print("Человек обнаружен!")

        break


# =========================
# Камера
# =========================

video = cv2.VideoCapture(0)

time.sleep(1)


while True:

    ret, frame = video.read()

    if not ret:
        break


    small_frame = cv2.resize(
        frame,
        (0,0),
        fx=0.25,
        fy=0.25
    )


    rgb_small = cv2.cvtColor(
        small_frame,
        cv2.COLOR_BGR2RGB
    )


    locations = face_recognition.face_locations(
        rgb_small
    )


    encodings = face_recognition.face_encodings(
        rgb_small,
        locations
    )


    for encoding, location in zip(encodings, locations):

        matches = face_recognition.compare_faces(
            known_encodings,
            encoding
        )

        name = "Unknown"


        if True in matches:

            index = matches.index(True)

            name = known_names[index]

            print(
                "Добро пожаловать:",
                name
            )

        else:

            print(
                "Неизвестный человек"
            )


        top, right, bottom, left = location

        top *= 4
        right *= 4
        bottom *= 4
        left *= 4


        cv2.rectangle(
            frame,
            (left, top),
            (right, bottom),
            (0,255,0),
            2
        )


        cv2.putText(
            frame,
            name,
            (left, top-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0,255,0),
            2
        )


    cv2.imshow(
        "MVP Face Security",
        frame
    )


    if cv2.waitKey(1) & 0xFF == ord("q"):
        break



video.release()
cv2.destroyAllWindows()