"""
🟢 EASY · Exercise F1: Two pages
Task: pages / and /about, each with a link to the other.

1. TYPE the two routes from 03-PRACTICE.md, Exercise F1, in the marked place below.
2. Run it (terminal in the practice/flask/f1_two_pages folder):
       python app.py
   Then open http://127.0.0.1:8000 . Stop with Ctrl+C.
3. "Your turn": make the change from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return '<h1>Home Page</h1><a href="/about">Go to About</a><br><a href="/hobbies">My Hobbies</a>'


@app.route("/about")
def about():
    return '<h1>About Page</h1><a href="/">Go to Home</a>'
@app.route("/hobbies")
def hobbies():
    return '<h1>My Hobbies</h1><p>Music and drawing</p><a href="/">Go to Home</a>'

if __name__ == "__main__":
    app.run(debug=True, port=8000)
