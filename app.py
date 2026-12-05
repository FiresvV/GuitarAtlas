from flask import Flask, render_template

from theory.guitar import generate_fretboard
from theory.scales import build_scale


app = Flask(__name__)


@app.route("/")
def home():

    fretboard = generate_fretboard()

    scale = build_scale(
        "G",
        "major"
    )

    return render_template(
        "fretboard.html",
        fretboard=fretboard,
        scale=scale
    )

if __name__ == "__main__":
    app.run(debug=True)