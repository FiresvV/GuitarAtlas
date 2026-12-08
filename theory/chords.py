NOTES = [
    "C",
    "C#",
    "D",
    "D#",
    "E",
    "F",
    "F#",
    "G",
    "G#",
    "A",
    "A#",
    "B",
]

CHORD_PATTERNS = {

    "major": [0, 4, 7],

    "minor": [0, 3, 7],

    "diminished": [0, 3, 6]

}


def build_chord(root, chord_type="major"):

    start_index = NOTES.index(root)

    pattern = CHORD_PATTERNS[chord_type]

    return [
        NOTES[(start_index + interval) % 12]
        for interval in pattern
    ]