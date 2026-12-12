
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
    "Never stop learning.",
    "Discipline is the key to success.",
    "Believe in yourself.",
    "Your future depends on what you do today."
]

@app.route("/")
def home():
    previous_quote = request.args.get("previous")

    available_quotes = [
        quote for quote in quotes
        if quote != previous_quote
    ]

    new_quote = random.choice(available_quotes)

    return render_template(
        "index.html",
        quote=new_quote
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
