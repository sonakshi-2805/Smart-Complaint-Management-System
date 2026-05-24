from flask import Flask, render_template, request
from db import get_db_connection

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("register.html")


@app.route("/register", methods=["POST"])
def register():
    name = request.form["name"]
    email = request.form["email"]
    password = request.form["password"]

    conn = get_db_connection()
    cursor = conn.cursor()

    query = "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)"
    values = (name, email, password)

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()

    return "User Registered Successfully 🚀"


# LOGIN PAGE OPEN
@app.route("/login")
def login_page():
    return render_template("login.html")


# LOGIN CHECK
@app.route("/login_user", methods=["POST"])
def login_user():
    email = request.form["email"]
    password = request.form["password"]

    conn = get_db_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE email=%s AND password=%s"
    cursor.execute(query, (email, password))
    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if user:
        return render_template("complaint.html")
    else:
        return "Invalid Email or Password ❌"
    


# COMPLAINT PAGE
@app.route("/complaint")
def complaint_page():
    return render_template("complaint.html")


# SAVE COMPLAINT
@app.route("/submit_complaint", methods=["POST"])
def submit_complaint():
    title = request.form["title"]
    description = request.form["description"]

    conn = get_db_connection()
    cursor = conn.cursor()

    query = "INSERT INTO complaints (title, description) VALUES (%s, %s)"
    cursor.execute(query, (title, description))
    conn.commit()

    cursor.close()
    conn.close()

    return "Complaint Submitted Successfully ✅"
@app.route("/admin")
def admin_login():
    return render_template("admin.html")


@app.route("/admin_login", methods=["POST"])
def admin_login_check():
    username = request.form["username"]
    password = request.form["password"]

    conn = get_db_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM admin WHERE username=%s AND password=%s"
    cursor.execute(query, (username, password))
    admin = cursor.fetchone()

    cursor.close()
    conn.close()

    if admin:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM complaints")
        data = cursor.fetchall()

        cursor.close()
        conn.close()

        return render_template("dashboard.html", complaints=data)
    else:
        return "Invalid Admin Login ❌"


if __name__ == "__main__":
    app.run(debug=True)
    