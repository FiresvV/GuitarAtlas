from flask import Flask, render_template

from theory.guitar import generate_fretboard

app = Flask(__name__)


@app.route("/")
def home():

    fretboard = generate_fretboard()

    return render_template(
        "fretboard.html",
        fretboard=fretboard
    )


if __name__ == "__main__":
    app.run(debug=True)