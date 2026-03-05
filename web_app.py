from flask import Flask, redirect
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Face Recognition Attendance System</h1>
    <a href='/register'><button>Register User</button></a><br><br>
    <a href='/attendance'><button>Mark Attendance</button></a>
    """

@app.route("/register")
def register():
    os.system("python main.py 1")
    return redirect("/")

@app.route("/attendance")
def attendance():
    os.system("python main.py 2")
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)