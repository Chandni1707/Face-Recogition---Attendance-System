# Face-Recogition---Attendance-System

# Face Recognition Attendance System

## Overview

The **Face Recognition Attendance System** is a computer vision–based application that automatically records attendance by recognizing a person’s face through a webcam. The system detects a face, compares it with previously registered users, and marks attendance if a match is found. If the system detects a face for the first time, it allows the user to register and stores their facial embedding for future recognition.

This project demonstrates the practical application of **computer vision**, **deep learning**, and **database management** in building an automated attendance system.

---

## Features

* Face detection using OpenCV
* Face recognition using deep learning embeddings
* Automatic user registration for first-time detection
* Daily attendance marking
* Prevention of duplicate attendance entries on the same day
* Local database storage for users and attendance records
* Easy execution using Windows PowerShell

---

## Technologies Used

* Python
* OpenCV
* DeepFace
* NumPy
* Pandas
* SQLite Database

---

## Project Structure

```
FaceAttendanceSystem/
│
├── database/
│   └── attendance.db
│
├── dataset/
│   └── stored face images
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/face-attendance-system.git
cd face-attendance-system
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install opencv-python
pip install deepface
pip install numpy
pip install pandas
```

---

## How to Run the Project

1. Open **Windows PowerShell** in the project folder.

2. Activate the virtual environment:

```bash
venv\Scripts\activate
```

3. Run the program:

```bash
python main.py
```

4. The webcam will open.

5. The system will:

* Detect a face
* Register the user if it is the first time
* Mark attendance if the user already exists in the database

---

## System Workflow

1. Start the program
2. Capture image from webcam
3. Detect face in the frame
4. Generate facial embedding
5. Compare embedding with stored database
6. If match found → Mark attendance
7. If no match → Register new user

---

## Database Schema

### Users Table

| Field     | Description             |
| --------- | ----------------------- |
| id        | Unique user ID          |
| name      | Name of registered user |
| embedding | Facial feature vector   |

### Attendance Table

| Field   | Description             |
| ------- | ----------------------- |
| user_id | ID of user              |
| date    | Attendance date         |
| time    | Timestamp of attendance |

---

## Future Improvements

* Web-based dashboard for attendance monitoring
* Liveness detection to prevent spoofing
* Multi-face detection and recognition
* Cloud database integration
* Mobile application integration

---

## Applications

* College attendance management
* Office employee attendance
* Secure access control systems
* Smart classroom systems

---

## Author

**Gunna Chandini**
B.Tech Computer Science and Engineering
Indian Institute of Engineering Science and Technology (IIEST), Shibpur

---

## License

This project is for academic and educational purposes.
