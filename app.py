from flask import Flask, render_template, request

from theory.guitar import generate_fretboard, STRING_SETS
from theory.scales import build_scale, NOTES, get_triad
from theory.chords import build_chord
from theory.voicings import (
    get_root_string,
    get_string_set,
    find_triad_shapes,
    get_triad_notes,
)
from theory.progressions import (
    get_diatonic_triads
)

app = Flask(__name__)

from flask import redirect, url_for
@app.route("/")
def home():

    return redirect(
        url_for("scales")
    )

@app.route("/scales")
def scales():

    root = request.args.get(
        "root",
        "G"
    )

    fretboard = generate_fretboard()

    scale_type = request.args.get(
    "scale_type",
    "major"
    )

    scale = build_scale(
        root,
        scale_type
    )

    triad_type = (
    "minor"
    if scale_type == "minor"
    else "major"
    )

    triad = get_triad(
        root,
        triad_type
    )

    return render_template(
        "fretboard.html",
        fretboard=fretboard,
        scale=scale,
        triad=triad,
        notes=NOTES,
        selected_root=root,
        selected_scale_type=scale_type
    )

@app.route("/chords")
def chords():

    root = request.args.get(
        "root",
        "C"
    )

    chord_type = request.args.get(
        "chord_type",
        "major"
    )

    fretboard = generate_fretboard()

    chord = build_chord(
        root,
        chord_type
    )

    triad = get_triad(
    root,
    chord_type
    )

    return render_template(
        "chords.html",
        fretboard=fretboard,
        chord=chord,
        triad=triad,
        notes=NOTES,
        chord_type=chord_type,
        selected_root=root
    )

@app.route("/triads")
def triads():

    root = request.args.get(
        "root",
        "C"
    )

    triad_type = request.args.get(
        "triad_type",
        "major"
    )

    string_set = request.args.get(
        "string_set",
        "GBE"
    )
    allowed_strings = STRING_SETS[string_set]

    

    fretboard = generate_fretboard()

    triad = get_triad(
        root,
        triad_type
    )
   
    shapes = find_triad_shapes(
    fretboard,
    triad,
    string_set
    )
    for shape in shapes:

        print(
            shape["inversion"],
            [
                (
                    n["string"],
                    n["fret"],
                    n["note"]
                )
                for n in shape["notes"]
            ]
        )

    shape_notes = {}

    for shape in shapes:

        for n in shape["notes"]:

            key = (
                n["string"],
                n["fret"]
            )

            shape_notes[key] = shape["inversion"]

    print(shape_notes)

    return render_template(
        "triads.html",
        fretboard=fretboard,
        triad=triad,
        notes=NOTES,
        selected_root=root,
        triad_type=triad_type,
        string_set=string_set,
        allowed_strings=allowed_strings,
        shapes=shapes,
        shape_notes=shape_notes,
    )

@app.route("/progressions")
def progressions():

    root = request.args.get(
        "root",
        "C"
    )

    string_set = request.args.get(
        "string_set",
        "GBE"
    )

    progression = get_diatonic_triads(
        root
    )
    selected_chord = request.args.get(
    "selected_chord",
    root
    )
    print(
    "selected_chord =",
    repr(selected_chord)
    )

    
    selected_type = request.args.get(
    "selected_type",
    "major"
    )
    print(
            "selected_type =",
            repr(selected_type)
        )
    selected_triad = get_triad(
    selected_chord,
    selected_type
    )

    fretboard = generate_fretboard()

    allowed_strings = STRING_SETS[string_set]

    shape_notes = {}
    shapes = find_triad_shapes(
        fretboard,
        selected_triad,
        string_set
        )

    for shape in shapes:

        for n in shape["notes"]:

            shape_notes[
                (
                    n["string"],
                    n["fret"]
                )
            ] = shape["inversion"]

    

    return render_template(
        "progressions.html",
        progression=progression,
        selected_root=root,
        string_set=string_set,
        notes=NOTES,
        selected_chord=selected_chord,
        selected_type=selected_type,
        selected_triad=selected_triad,
        fretboard=fretboard,
        shapes=shapes,
        allowed_strings=allowed_strings,
        shape_notes=shape_notes,

    )

if __name__ == "__main__":
    app.run(debug=True)