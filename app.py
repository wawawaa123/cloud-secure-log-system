from flask import Flask, render_template, request, redirect, session
import sqlite3
from logger import logger

app = Flask(__name__)
app.secret_key = "cloudlogproject"

DATABASE = "database.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/", methods=["GET", "POST"])
def login():

    if "username" in session:
        return redirect("/dashboard")

    error = None

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password),
        )

        user = cursor.fetchone()

        conn.close()

        if user:

            session["username"] = user["username"]

            # Kirim log login berhasil
            logger.info(
                "Login berhasil",
                extra={
                    "username": username,
                    "status": "success"
                }
            )

            return redirect("/dashboard")

        else:

            
            logger.warning(
                "Login gagal",
                extra={
                    "username": username,
                    "status": "failed"
                }
            )

            error = "Username atau Password salah!"

    return render_template("login.html", error=error)


@app.route("/dashboard")
def dashboard():

    if "username" not in session:
        return redirect("/")

    
    logger.info(
        "Dashboard dibuka",
        extra={
            "username": session["username"]
        }
    )

    return render_template(
        "dashboard.html",
        username=session["username"]
    )


@app.route("/logout")
def logout():

    if "username" in session:

        logger.info(
            "Logout",
            extra={
                "username": session["username"]
            }
        )

    session.clear()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)