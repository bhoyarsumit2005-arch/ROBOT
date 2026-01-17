from flask import Flask, render_template, request, redirect, url_for, session
import pymysql
from werkzeug.security import generate_password_hash, check_password_hash
from assistant import process_command

app = Flask(__name__)
app.secret_key = "your_secret_key"

# ====== MySQL Connection ======
conn = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="robo_db",
    cursorclass=pymysql.cursors.DictCursor
)

# ---------------- LOGIN ----------------
@app.route("/", methods=["GET", "POST"])
def login():
    msg = ""
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE email=%s", (email,))
        user = cur.fetchone()

        if user and check_password_hash(user["password"], password):
            session["user"] = email
            return redirect(url_for("user_dashboard"))
        else:
            msg = "Invalid Email or Password ❌"

    return render_template("login.html", message=msg)

# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():
    msg = ""
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE email=%s", (email,))
        existing = cur.fetchone()

        if existing:
            msg = "Email already exists ❌"
        else:
            hashed_pw = generate_password_hash(password)

            cur.execute(
                "INSERT INTO users (name, email, password) VALUES (%s,%s,%s)",
                (name, email, hashed_pw)
            )
            conn.commit()
            return redirect("/")

    return render_template("register.html", message=msg)

# ---------------- CHAT PAGE ----------------
@app.route("/chat", methods=["GET","POST"])
def chat():
    if "user" not in session:
        return redirect("/")

    reply = ""

    cur = conn.cursor()
    cur.execute(
        "SELECT user_text, bot_reply FROM chat WHERE username=%s ORDER BY id DESC LIMIT 20",
        (session["user"],)
    )
    history = cur.fetchall()[::-1]

    if request.method == "POST":
        text = request.form["command"]
        reply = process_command(text)

        cur.execute(
            "INSERT INTO chat(username,user_text,bot_reply,created) VALUES(%s,%s,%s,NOW())",
            (session["user"], text, reply)
        )
        conn.commit()

        return redirect("/chat")

    return render_template("dashboard_user.html", history=history, reply=reply)

# ---------------- USER DASHBOARD ----------------
@app.route("/user/dashboard")
def user_dashboard():
    return redirect("/chat")

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
