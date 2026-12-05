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

    "major": [0, 2, 4, 5, 7, 9, 11]

}


def build_scale(root, scale_type="major"):

    start_index = NOTES.index(root)

    pattern = SCALE_PATTERNS[scale_type]

    return [
        NOTES[(start_index + interval) % 12]
        for interval in pattern
    ]

if __name__ == "__main__":

    print("C Major")
    print(build_scale("C", "major"))

    print()

    print("G Major")
    print(build_scale("G", "major"))

    print()

    print("A Major")
    print(build_scale("A", "major"))