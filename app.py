import os
from flask import Flask, render_template, request, redirect, url_for, flash
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

# Change these to your own business details
BRAND = "Stashly"
TAGLINE = "Save a little every day. Watch it grow."


@app.route("/")
def home():
    return render_template("index.html", brand=BRAND, tagline=TAGLINE)


@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    if not name or not email:
        flash("Please enter your name and email.", "danger")
    else:
        # Nothing is saved anywhere - we only show a thank-you message
        flash(f"Thank you, {name}! We will be in touch soon.", "success")
    return redirect(url_for("home") + "#contact")


if __name__ == "__main__":
    app.run(debug=True)
