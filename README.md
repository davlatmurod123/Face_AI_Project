# Face AI Project

This is an MVP face recognition project built with Python, OpenCV, `face_recognition`, and Arduino. The main idea is to recognize a person from a stored face database, save face encodings in SQLite, and display the result on the live video stream.

## Features

- creates the `people.db` database;
- loads people photos from the `photos/` folder;
- converts faces into vector em beddings (encodings);
- compares detected faces with known faces in real time;
- waits for a signal from Arduino on `COM3` before starting the camera;
- shows the person's name on the frame or marks the face as `Unknown`.

## Project Structure

- `create_db.py` — creates the `people` and `face_encodings` tables and inserts sample users.
- `encode_faces.py` — reads images from `photos/`, generates face encodings, and stores them in the database.
- `main_mvp.py` — main face recognition workflow using the camera and Arduino.
- `arduino_connect.py` — simple test script to check the Arduino connection.
- `sketch_aug5a/` — Arduino sketch for sensor/signal support.
- `photos/` — folder with face images.

## Requirements

Before running the project, install:

- Python 3.9+
- OpenCV
- `face_recognition`
- `pyserial`
- SQLite

Install example:

```bash
pip install opencv-python face_recognition pyserial
```

> On Windows, you may need additional setup for `dlib` and `cmake`.

## Preparing the Database

1. Make sure your face images are placed in the `photos/` folder.
2. Run:

```bash
python create_db.py
```

3. Then generate face encodings:

```bash
python encode_faces.py
```

## Running the System

1. Connect Arduino to your computer.
2. Make sure the device is available on `COM3`.
3. Start the main script:

```bash
python main_mvp.py
```

### What happens at startup

- the script opens the Arduino serial port;
- waits for the `PERSON_DETECTED` string;
- then starts the webcam;
- continuously performs face detection and draws bounding boxes around detected faces.

## Usage

- Press `q` to stop the program.
- If a person is found in the database, their name and age are displayed.
- If the face is unknown, the program shows `Unknown`.

## Notes

- In the current code, the Arduino port is hardcoded as `COM3`.
- If your COM port is different, update the corresponding line in `main_mvp.py` and `arduino_connect.py`.
- `face_recognition` requires a working Python environment with `dlib` support.
- The project currently uses demo data and sample records in the database.

## Possible Improvements

- add a web interface or API;
- store photos and user data through a dedicated admin panel;
- improve recognition robustness under poor lighting conditions;
- add event logging and visit history.

## License

This project is intended for educational and demonstration purposes.
