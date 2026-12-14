
from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

quotes = [
    "Small steps lead to big results.",
    "Learn something new every day.",
    "Consistency beats perfection.",
    "Build, break, learn, repeat.",
    "Progress is better than perfection.",
    "Dream big, start small.",
    "Discipline is the key to success.",
    "Never stop learning.",
    "Believe in yourself.",
    "Success requires patience.",
    "Your only limit is your mindset.",
    "Stay focused and keep growing.",
    "Make every day count.",
    "Failure is part of learning.",
    "Work hard, stay humble."
]


def generate_quote(previous=None):
    available_quotes = [
        quote for quote in quotes
        if quote != previous
    ]

    return random.choice(available_quotes or quotes)


@app.route("/")
def home():
    previous = request.args.get("previous")

    return render_template(
        "index.html",
        quote=generate_quote(previous),
        total_quotes=len(quotes),
        version="4.0"
    )


@app.route("/api/quote")
def quote_api():
    previous = request.args.get("previous")

    response = jsonify({
        "quote": generate_quote(previous),
        "total_quotes": len(quotes)
    })

    response.headers["Cache-Control"] = "no-store"

    return response


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
