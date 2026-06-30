from flask import Flask, request, jsonify, send_from_directory
from flask_mail import Mail, Message
from dotenv import load_dotenv
import os
import sqlite3

# ==========================
# Load Environment Variables
# ==========================

load_dotenv()

app = Flask(__name__, static_folder=".", static_url_path="")

# ==========================
# Gmail Configuration
# ==========================

app.config["MAIL_SERVER"] = "smtp.gmail.com"
app.config["MAIL_PORT"] = 587
app.config["MAIL_USE_TLS"] = True
app.config["MAIL_USE_SSL"] = False
app.config["MAIL_USERNAME"] = os.getenv("EMAIL_USER")
app.config["MAIL_PASSWORD"] = os.getenv("EMAIL_PASS")
app.config["MAIL_DEFAULT_SENDER"] = os.getenv("EMAIL_USER")

mail = Mail(app)

# ==========================
# Visitor Database
# ==========================

def init_db():
    conn = sqlite3.connect("visitors.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS visitors (
            id INTEGER PRIMARY KEY,
            count INTEGER
        )
    """)

    cursor.execute("SELECT * FROM visitors WHERE id=1")

    if cursor.fetchone() is None:
        cursor.execute("INSERT INTO visitors(id,count) VALUES(1,0)")

    conn.commit()
    conn.close()

init_db()

# ==========================
# Home Page
# ==========================

@app.route("/")
def home():

    conn = sqlite3.connect("visitors.db")
    cursor = conn.cursor()

    cursor.execute("UPDATE visitors SET count=count+1 WHERE id=1")

    conn.commit()
    conn.close()

    return send_from_directory(".", "index.html")

# ==========================
# Visitor API
# ==========================

@app.route("/visitors")
def visitors():

    conn = sqlite3.connect("visitors.db")
    cursor = conn.cursor()

    cursor.execute("SELECT count FROM visitors WHERE id=1")

    count = cursor.fetchone()[0]

    conn.close()

    return jsonify({"count": count})

# ==========================
# Contact Form
# ==========================

@app.route("/contact", methods=["POST"])
def contact():

    data = request.get_json()

    name = data.get("name")
    email = data.get("email")
    subject = data.get("subject")
    message = data.get("message")

    try:

        # Email to You

        owner_mail = Message(
            subject=f"📩 New Portfolio Message - {subject}",
            recipients=["noorulainsarfraz2@gmail.com"]
        )

        owner_mail.body = f"""
New Portfolio Contact

Name:
{name}

Email:
{email}

Subject:
{subject}

Message:
{message}
"""

        mail.send(owner_mail)

        # Auto Reply

        auto_reply = Message(
            subject="Thank you for contacting Noorulain",
            recipients=[email]
        )

        auto_reply.body = f"""
Hi {name},

Thank you for contacting me!

I have received your message successfully.

I will review your message and get back to you as soon as possible.

Thank you for visiting my portfolio.

Best Regards,

Noorulain Sarfraz
Generative AI Engineer
Frontend Web Developer
"""

        mail.send(auto_reply)

        return jsonify({
            "success": True,
            "message": "Message sent successfully!"
        })

    except Exception as e:

        return jsonify({
            "success": False,
            "message": str(e)
        })

# ==========================
# Run App
# ==========================

if __name__ == "__main__":
    app.run(debug=True)