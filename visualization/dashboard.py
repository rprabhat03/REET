from flask import Flask, render_template, jsonify
from middlebox.stats import load_stats
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates")
)

@app.route("/")
def dashboard():
    return render_template("dashboard.html")


@app.route("/stats")
def stats():
    data = load_stats()

    total = data["total"]
    forwarded = data["forwarded"]
    saved = data["saved"]

    if total == 0:
        percent = 0
    else:
        percent = round((saved / total) * 100, 2)

    return jsonify({
        "total": total,
        "forwarded": forwarded,
        "saved": saved,
        "percent": percent
    })


app.run(port=5000, debug=True)