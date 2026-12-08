"""
Music scale generation functions.

Guitar Atlas v0.5
"""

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

SCALE_PATTERNS = {

    "major": [0, 2, 4, 5, 7, 9, 11],
    "minor": [0, 2, 3, 5, 7, 8, 10],

}

TRIAD_PATTERNS = {

    "major": {
        "root": 0,
        "third": 4,
        "fifth": 7
    },

    "minor": {
        "root": 0,
        "third": 3,
        "fifth": 7
    },

    "diminished": {
        "root": 0,
        "third": 3,
        "fifth": 6
    }

}


def build_scale(root, scale_type="major"):

    start_index = NOTES.index(root)

    pattern = SCALE_PATTERNS[scale_type]

    return [
        NOTES[(start_index + interval) % 12]
        for interval in pattern
    ]

def get_triad(root, triad_type="major"):

    start_index = NOTES.index(root)

    pattern = TRIAD_PATTERNS[triad_type]

    return {
        "root": NOTES[(start_index + pattern["root"]) % 12],
        "third": NOTES[(start_index + pattern["third"]) % 12],
        "fifth": NOTES[(start_index + pattern["fifth"]) % 12]
    }

if __name__ == "__main__":

    print("C Major")
    print(build_scale("C", "major"))

    print()

    print("G Major")
    print(build_scale("G", "major"))

    print()

    print("A Major")
    print(build_scale("A", "major"))


