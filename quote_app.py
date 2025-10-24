from flask import Flask
import random

app = Flask(__name__)

quotes = [
    "Believe you can and you're halfway there. – Theodore Roosevelt",
    "The only limit to our realization of tomorrow is our doubts of today. – FDR",
    "Do what you can with what you have, where you are. – Theodore Roosevelt",
    "Success is not final, failure is not fatal: It is the courage to continue that counts. – Winston Churchill",
    "Keep going. Everything you need will come to you at the perfect time."
]

@app.route("/")
def home():
    return f"<h1>💡 Random Quote:</h1><p>{random.choice(quotes)}</p>"

if __name__ == "__main__":
    app.run(debug=True)     #run pip install flask
                             #run python quote_app.py
