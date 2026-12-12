"""Suvel Traders website (Flask), ready for Vercel.

Local:   pip install -r requirements.txt  ->  python app.py
Vercel:  push to GitHub (or run `vercel`). Images live in public/images.
"""
import os
from flask import Flask, render_template, send_from_directory

BASE = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, static_folder=None)


@app.route("/")
def home():
    return render_template("index.html")


# Vercel serves public/ from its CDN; this route does the same when running locally.
@app.route("/images/<path:name>")
def images(name):
    return send_from_directory(os.path.join(BASE, "public", "images"), name)


if __name__ == "__main__":
    app.run(debug=True)
