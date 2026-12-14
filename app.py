
from flask import Flask, render_template, request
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

@app.route("/")
def home():
    previous_quote = request.args.get("previous")

    available_quotes = [
        quote for quote in quotes
        if quote != previous_quote
    ]

    return render_template(
        "index.html",
        quote=random.choice(available_quotes),
        total_quotes=len(quotes),
        version="3.0"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
