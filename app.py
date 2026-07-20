from flask import Flask, render_template, request
import sqlite3
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# ---------------- HOME ----------------

@app.route("/")
def first():
    return render_template("login.html")
# ---------------- ABOUT ----------------

@app.route("/about")
def about():
    return render_template("about.html")


# ---------------- CONTACT ----------------

@app.route("/contact")
def contact():
    return render_template("contact.html")


# ---------------- LOGIN ----------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "Madhu" and password == "madhu@2019":
            return render_template("index.html")
        else:
            return "<h2>Invalid Username or Password</h2>"

    return render_template("login.html")

# ---------------- COMPLAINT ----------------

@app.route("/complaint", methods=["GET", "POST"])
def complaint():

    if request.method == "POST":

        name = request.form["name"]
        mobile = request.form["mobile"]
        complaint_type = request.form["type"]
        description = request.form["description"]

        conn = sqlite3.connect("cybercrime.db")
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO complaints
        (name, mobile, complaint_type, description)
        VALUES (?, ?, ?, ?)
        """, (name, mobile, complaint_type, description))

        conn.commit()
        conn.close()

        return "<h2>Complaint Submitted Successfully!</h2><br><a href='/'>Go Home</a>"

    return render_template("complaint.html")

# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():

    conn = sqlite3.connect("cybercrime.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # All complaints
    cursor.execute("SELECT * FROM complaints")
    complaints = cursor.fetchall()

    # Statistics
    cursor.execute("SELECT COUNT(*) FROM complaints")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM complaints WHERE status='Pending'")
    pending = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM complaints WHERE status='Under Investigation'")
    investigating = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM complaints WHERE status='Closed'")
    closed = cursor.fetchone()[0]

    conn.close()

    return render_template(
        "dashboard.html",
        complaints=complaints,
        total=total,
        pending=pending,
        investigating=investigating,
        closed=closed
    )

   
# ---------------- DELETE ----------------

@app.route("/delete/<int:id>")
def delete(id):

    conn = sqlite3.connect("cybercrime.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM complaints WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return "<h2>Complaint Deleted Successfully!</h2><br><a href='/dashboard'>Back to Dashboard</a>"

# ---------------- SEARCH ----------------

@app.route("/search", methods=["GET", "POST"])
def search():

    complaints = []

    if request.method == "POST":

        mobile = request.form["mobile"]

        conn = sqlite3.connect("cybercrime.db")
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM complaints WHERE mobile=?",
            (mobile,)
        )

        complaints = cursor.fetchall()

        conn.close()

    return render_template("search.html", complaints=complaints)

@app.route("/logout")
def logout():
    return render_template("login.html")

# ---------------- CDR ANALYSIS ----------------

@app.route("/cdr", methods=["GET", "POST"])
def cdr():

    records = []

    if request.method == "POST":

        mobile = request.form["mobile"]

        # Demo CDR Data
        records = [
            {
                "number": "9876543210",
                "date": "10-07-2026",
                "time": "10:15 AM",
                "duration": "120 sec",
                "type": "Incoming"
            },
            {
                "number": "9123456789",
                "date": "10-07-2026",
                "time": "11:40 AM",
                "duration": "45 sec",
                "type": "Outgoing"
            },
            {
                "number": "9000011111",
                "date": "11-07-2026",
                "time": "09:20 PM",
                "duration": "300 sec",
                "type": "Incoming"
            }
        ]

    return render_template("cdr.html",
     records=records)

# ---------------- INVESTIGATION ----------------
@app.route("/investigation", methods=["GET", "POST"])
def investigation():

    if request.method == "POST":

        complaint_id = request.form["id"]
        notes = request.form["notes"]

        conn = sqlite3.connect("cybercrime.db")
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE complaints SET investigation_notes=? WHERE id=?",
            (notes, complaint_id)
        )

        conn.commit()
        conn.close()

        return "<h2>Investigation Notes Saved Successfully</h2><a href='/dashboard'>Back to Dashboard</a>"

    return render_template("investigation.html")

# ---------------- TRANSACTION ANALYSIS ----------------

@app.route("/transaction", methods=["GET", "POST"])
def transaction():

    result = None

    if request.method == "POST":

        transaction_id = request.form["transaction"]

        # Demo data
        result = {
            "id": transaction_id,
            "amount": "₹25,000",
            "bank": "State Bank of India",
            "status": "Successful",
            "risk": "High Risk"
        }

    return render_template("transaction.html", result=result)


@app.route("/case/<int:id>")
def case(id):

    conn = sqlite3.connect("cybercrime.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM complaints WHERE id=?", (id,))
    complaint = cursor.fetchone()

    conn.close()

    return render_template("case.html", complaint=complaint)


@app.route("/report/<int:id>")
def report(id):

    conn = sqlite3.connect("cybercrime.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM complaints WHERE id=?",
        (id,)
    )

    complaint = cursor.fetchone()

    conn.close()

    return render_template(
        "report.html",
        complaint=complaint
    )


# ---------------- IP ANALYSIS ----------------

@app.route("/ip", methods=["GET", "POST"])
def ip():

    result = None

    if request.method == "POST":

        ip = request.form["ip"]

        # Demo Investigation Result
        result = {
            "ip": ip,
            "country": "India",
            "state": "Tamil Nadu",
            "city": "Coimbatore",
            "isp": "BSNL",
            "risk": "Medium",
            "status": "Under Investigation"
        }

    return render_template("ip.html", result=result)
# ---------------- RUN APP ----------------

if __name__ == "__main__":
    app.run(debug=True)
