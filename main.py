import cv2
import os
import numpy as np
import pandas as pd
from datetime import datetime

# Create folders if not exist
if not os.path.exists("dataset"):
    os.makedirs("dataset")
if not os.path.exists("trainer"):
    os.makedirs("trainer")

face_detector = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
recognizer = cv2.face.LBPHFaceRecognizer_create()

def register_user():
    user_id = input("Enter User ID: ")
    name = input("Enter Name: ")

    cam = cv2.VideoCapture(0)
    count = 0

    while True:
        ret, img = cam.read()
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = face_detector.detectMultiScale(gray, 1.3, 5)

        for (x,y,w,h) in faces:
            count += 1
            cv2.imwrite(f"dataset/User.{user_id}.{count}.jpg", gray[y:y+h,x:x+w])
            cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)

        cv2.imshow('Register Face', img)

        if cv2.waitKey(1) == 27 or count >= 50:
            break

    cam.release()
    cv2.destroyAllWindows()

    print("User Registered Successfully!")
    train_model()


def train_model():
    print("Training Model...")
    faces = []
    ids = []

    for image in os.listdir("dataset"):
        img_path = os.path.join("dataset", image)
        gray_img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        user_id = int(image.split(".")[1])

        faces.append(gray_img)
        ids.append(user_id)

    recognizer.train(faces, np.array(ids))
    recognizer.save("trainer/trainer.yml")
    print("Model Trained Successfully!")


def mark_attendance(name):
    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    if not os.path.exists("attendance.csv"):
        df = pd.DataFrame(columns=["Name", "Date", "Time"])
        df.to_csv("attendance.csv", index=False)

    df = pd.read_csv("attendance.csv")

    if name not in df["Name"].values:
        df.loc[len(df)] = [name, date, time]
        df.to_csv("attendance.csv", index=False)
        print("Attendance Marked!")


def recognize_face():
    if not os.path.exists("trainer/trainer.yml"):
        print("No trained model found. Please register first.")
        return

    recognizer.read("trainer/trainer.yml")
    cam = cv2.VideoCapture(0)

    while True:
        ret, img = cam.read()
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = face_detector.detectMultiScale(gray, 1.3, 5)

        for (x,y,w,h) in faces:
            id, confidence = recognizer.predict(gray[y:y+h,x:x+w])

            if confidence < 70:
                name = f"User_{id}"
                mark_attendance(name)
                cv2.putText(img, name, (x,y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)
            else:
                cv2.putText(img, "Unknown", (x,y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,255), 2)

            cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)

        cv2.imshow("Face Recognition", img)

        if cv2.waitKey(1) == 27:
            break

    cam.release()
    cv2.destroyAllWindows()


print("1. Register User")
print("2. Recognize & Mark Attendance")

choice = input("Enter choice: ")

if choice == "1":
    register_user()
elif choice == "2":
    recognize_face()
else:
    print("Invalid Choice")