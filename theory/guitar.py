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

TUNING = [
    "E",
    "A",
    "D",
    "G",
    "B",
    "E"
]

STRING_SETS = {

    "GBE": [3, 4, 5],

    "DGB": [2, 3, 4],

    "ADG": [1, 2, 3],

    "DAE": [0, 1, 2]

}

FRET_COUNT = 15


def generate_fretboard():
    """
    Returns all notes on all strings.
    """

    fretboard = []

    for string_number, open_note in enumerate(TUNING):

        start_index = NOTES.index(open_note)

        string_notes = []

        for fret in range(FRET_COUNT + 1):

            note_index = (start_index + fret) % 12

            if fret == 0:
                x = 30
            else:
                x = 80 + ((fret - 0.5) * 70)

            string_notes.append({
                "string": string_number,
                "fret": fret,
                "note": NOTES[note_index],
                "x": x,
                "y": 80 + (string_number * 70)
            })

        fretboard.append(string_notes)

    return fretboard