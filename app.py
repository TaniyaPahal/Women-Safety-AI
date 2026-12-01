from flask import Flask, render_template, request, redirect, url_for, flash, session
import sqlite3
from datetime import datetime
import joblib
import random
import os

app = Flask(__name__)
app.secret_key = "women_safety_ai_secret"

# -------- LOAD ML MODEL -------- #

model = joblib.load("ml/model.pkl")
vectorizer = joblib.load("ml/vectorizer.pkl")

DATABASE = "database/women_safety.db"


# ---------------- DATABASE ---------------- #

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# ---------------- HOME ---------------- #

@app.route("/")
def home():
    return render_template("index.html")


# ---------------- ABOUT ---------------- #

@app.route("/about")
def about():
    return render_template("about.html")


# ---------------- CONTACT ---------------- #

@app.route("/contact", methods=["GET", "POST"])
def contact():

    if request.method == "POST":

        flash("Message Sent Successfully!", "success")
        return redirect("/contact")

    return render_template("contact.html")


# ---------------- REGISTER ---------------- #

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        gender = request.form["gender"]
        age = request.form["age"]
        address = request.form["address"]
        emergency_name = request.form["emergency_name"]
        emergency_phone = request.form["emergency_phone"]
        password = request.form["password"]

        conn = get_db_connection()

        conn.execute("""
        INSERT INTO users
        (name,email,phone,gender,age,address,
        emergency_name,emergency_phone,password)

        VALUES (?,?,?,?,?,?,?,?,?)

        """,

        (name,email,phone,gender,age,address,
        emergency_name,emergency_phone,password))

        conn.commit()
        conn.close()

        flash("Registration Successful!", "success")

        return redirect("/login")

    return render_template("register.html")


# ---------------- LOGIN ---------------- #

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = get_db_connection()

        user = conn.execute(

        "SELECT * FROM users WHERE email=? AND password=?",

        (email,password)

        ).fetchone()

        conn.close()

        if user:

            session["user_id"] = user["id"]
            session["username"] = user["name"]

            flash("Login Successful", "success")

            return redirect("/dashboard")

        else:

            flash("Invalid Email or Password", "danger")

    return render_template("login.html")


# ---------------- LOGOUT ---------------- #

@app.route("/logout")
def logout():

    session.clear()

    flash("Logged Out Successfully", "warning")

    return redirect("/")


# ---------------- DASHBOARD ---------------- #

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:

        return redirect("/login")

    conn = get_db_connection()

    history = conn.execute("""

    SELECT * FROM history

    WHERE user_id=?

    ORDER BY id DESC

    LIMIT 5

    """,

    (session["user_id"],)

    ).fetchall()

    total = conn.execute("""

    SELECT COUNT(*) FROM history

    WHERE user_id=?

    """,

    (session["user_id"],)

    ).fetchone()[0]

    conn.close()

    return render_template(

        "dashboard.html",

        history=history,

        total_predictions=total

    )


# ---------------- PROFILE ---------------- #

@app.route("/profile")
def profile():

    if "user_id" not in session:

        return redirect("/login")

    conn = get_db_connection()

    user = conn.execute(

    "SELECT * FROM users WHERE id=?",

    (session["user_id"],)

    ).fetchone()

    total = conn.execute(

    "SELECT COUNT(*) FROM history WHERE user_id=?",

    (session["user_id"],)

    ).fetchone()[0]

    conn.close()

    return render_template(

    "profile.html",

    user=user,

    total_predictions=total

    )


# ---------------- HISTORY ---------------- #

@app.route("/history")
def history():

    if "user_id" not in session:

        return redirect("/login")

    conn = get_db_connection()

    history = conn.execute("""

    SELECT *

    FROM history

    WHERE user_id=?

    ORDER BY id DESC

    """,

    (session["user_id"],)

    ).fetchall()

    conn.close()

    return render_template(

    "history.html",

    history=history,

    safe_count=5,

    danger_count=2

    )


# ---------------- DELETE HISTORY ---------------- #

@app.route("/delete/<int:id>")
def delete(id):

    conn = get_db_connection()

    conn.execute(

    "DELETE FROM history WHERE id=?",

    (id,)

    )

    conn.commit()

    conn.close()

    flash("Record Deleted Successfully","success")

    return redirect("/history")




# ---------------- PREDICT ---------------- #


@app.route("/predict", methods=["GET", "POST"])
def predict():

    if request.method == "POST":

        message = request.form["message"].strip()

        features = vectorizer.transform([message])
        result = model.predict(features)[0]
        prediction = str(result).strip()

        if hasattr(model, "predict_proba"):
            probabilities = model.predict_proba(features)[0]
            confidence = round(max(probabilities) * 100, 2)
        else:
            confidence = None

        if prediction.lower() == "danger":
            advice = "Move to a safe crowded place. Call emergency 112."

        elif prediction.lower() == "alert":
            advice = "Stay alert and inform a trusted person."

        elif prediction.lower() == "safe":
            advice = "No immediate danger indicators detected. Stay aware."

        else:
            advice = "Unknown prediction label: " + prediction

        conn = get_db_connection()

        conn.execute("""
            INSERT INTO history
            (user_id, message, risk, advice, date)
            VALUES (?, ?, ?, ?, ?)
        """, (
            session.get("user_id"),
            message,
            prediction,
            advice,
            datetime.now().strftime("%d-%m-%Y %H:%M")
        ))

        conn.commit()
        conn.close()

        return render_template(
            "result.html",
            message=message,
            prediction=prediction,
            advice=advice,
            confidence=confidence
        )

    return render_template("predict.html")

# ---------------- CHATBOT ---------------- #

@app.route("/chatbot")
def chatbot():

    return render_template("chatbot.html")

# ---------------- SOS ---------------- #
@app.route("/sos")
def sos():
    return render_template("sos.html")


# ---------------- RUN ---------------- #

if __name__ == "__main__":

    app.run(debug=True)