from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        connection = sqlite3.connect("attendance.db")
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM users WHERE username=? AND password=?",
                       (username,password))
        
        user = cursor.fetchone()
        connection.close()

        if user[3] == "Admin":
            return redirect(url_for("admin_dashboard"))
        elif user[3] == "student":
            return redirect(url_for("student_dashboard"))
        else:
            return "Invalid Username or Password"
    return render_template("login.html")

@app.route("/admin_dashboard")
def admin_dashboard():
    return render_template("admin_dashboard.html")

@app.route("/student_dashboard")
def student_dashboard():
    return render_template("student_dashboard.html")

if __name__ == "__main__":
    app.run(debug=True) 