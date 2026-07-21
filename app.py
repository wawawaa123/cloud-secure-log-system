from flask import Flask, render_template, request, redirect, session
import sqlite3
from logger import logger

app = Flask(__name__)
app.secret_key = "cloudlogproject"

DATABASE = "database.db"


# ===========================
# DATABASE
# ===========================

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# ===========================
# LOGIN
# ===========================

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

            logger.info(
                "User login successful",
                extra={
                    "username": username,
                    "activity": "Login",
                    "status": "Success"
                }
            )

            return redirect("/dashboard")

        else:

            logger.warning(
                "Failed login attempt",
                extra={
                    "username": username,
                    "activity": "Login",
                    "status": "Failed"
                }
            )

            error = "Username atau Password salah!"

    return render_template("login.html", error=error)


# ===========================
# DASHBOARD
# ===========================

@app.route("/dashboard")
def dashboard():

    if "username" not in session:
        return redirect("/")

    logger.info(
        "Dashboard viewed",
        extra={
            "username": session["username"],
            "activity": "Dashboard"
        }
    )

    return render_template(
        "dashboard.html",
        username=session["username"]
    )


# ===========================
# PROFILE
# ===========================

@app.route("/profile")
def profile():

    if "username" not in session:
        return redirect("/")

    logger.info(
        "Profile viewed",
        extra={
            "username": session["username"],
            "activity": "Profile"
        }
    )

    return render_template(
        "profile.html",
        username=session["username"]
    )


# ===========================
# ACTIVITY LOG
# ===========================

@app.route("/activity")
def activity():

    if "username" not in session:
        return redirect("/")

    logger.info(
        "Activity page viewed",
        extra={
            "username": session["username"],
            "activity": "Activity Log"
        }
    )

    return render_template(
        "activity.html",
        username=session["username"]
    )


# ===========================
# MONITORING
# ===========================

@app.route("/monitoring")
def monitoring():

    if "username" not in session:
        return redirect("/")

    logger.info(
        "Monitoring page viewed",
        extra={
            "username": session["username"],
            "activity": "Monitoring"
        }
    )

    return render_template(
        "monitoring.html",
        username=session["username"]
    )


# ===========================
# ABOUT
# ===========================

@app.route("/about")
def about():

    if "username" not in session:
        return redirect("/")

    logger.info(
        "About page viewed",
        extra={
            "username": session["username"],
            "activity": "About"
        }
    )

    return render_template(
        "about.html",
        username=session["username"]
    )


# ===========================
# LOGOUT
# ===========================

@app.route("/logout")
def logout():

    if "username" in session:

        logger.info(
            "User logout",
            extra={
                "username": session["username"],
                "activity": "Logout",
                "status": "Success"
            }
        )

    session.clear()

    return redirect("/")


# ===========================
# MAIN
# ===========================

if __name__ == "__main__":
    app.run(debug=True)