import tkinter as tk
import os

def register():
    os.system("python main.py 1")

def recognize():
    os.system("python main.py 2")

root = tk.Tk()
root.title("Face Recognition Attendance")
root.geometry("350x200")

tk.Label(root, text="Attendance System",
         font=("Arial", 14)).pack(pady=20)

tk.Button(root, text="Register User",
          command=register,
          width=20).pack(pady=10)

tk.Button(root, text="Mark Attendance",
          command=recognize,
          width=20).pack(pady=10)

tk.Button(root, text="Exit",
          command=root.destroy,
          width=20).pack(pady=10)

root.mainloop()