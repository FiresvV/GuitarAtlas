"""
Triad shape discovery for Guitar Atlas.

Principles

1. Triads are played on adjacent strings.

2. Valid string sets:

    GBE
    DGB
    ADG
    DAE

3. A valid triad shape normally spans
   no more than 4 frets.

4. Root Position:
   Root note appears on the lowest
   string of the selected string set.

5. First Inversion:
   Root note appears on the middle
   string of the selected string set.

6. Second Inversion:
   Root note appears on the highest
   string of the selected string set.

The objective is to find playable
guitar triad shapes rather than
simply highlighting triad notes.
"""


STRING_SETS = {

    "GBE": [3, 4, 5],

    "DGB": [2, 3, 4],

    "ADG": [1, 2, 3],

    "DAE": [0, 1, 2]

}


def get_string_set(string_set):
    """
    Returns the string numbers
    for a selected string set.
    """

    return STRING_SETS[string_set]


def get_root_string(string_set, inversion):
    """
    Returns the string that should
    contain the root note.
    """

    strings = STRING_SETS[string_set]

    if inversion == "root":
        return strings[0]

    if inversion == "first":
        return strings[1]

    if inversion == "second":
        return strings[2]

    raise ValueError(
        f"Unknown inversion: {inversion}"
    )


def get_triad_notes(triad):
    """
    Converts:

    {
        'root': 'C',
        'third': 'E',
        'fifth': 'G'
    }

    into

    ['C', 'E', 'G']
    """

    return [
        triad["root"],
        triad["third"],
        triad["fifth"]
    ]


def find_triad_shapes(
    fretboard,
    triad,
    string_set
):

    strings = STRING_SETS[string_set]

    string_1 = []
    string_2 = []
    string_3 = []

    for note in fretboard[strings[0]]:

        if note["note"] in (
            triad["root"],
            triad["third"],
            triad["fifth"]
        ):

            string_1.append(note)

    for note in fretboard[strings[1]]:

        if note["note"] in (
            triad["root"],
            triad["third"],
            triad["fifth"]
        ):

            string_2.append(note)

    for note in fretboard[strings[2]]:

        if note["note"] in (
            triad["root"],
            triad["third"],
            triad["fifth"]
        ):

            string_3.append(note)

    shapes = []

    for n1 in string_1:

        for n2 in string_2:

            for n3 in string_3:

                frets = [
                    n1["fret"],
                    n2["fret"],
                    n3["fret"]
                ]

                if max(frets) - min(frets) <= 4:

                    notes_used = {
                        n1["note"],
                        n2["note"],
                        n3["note"]
                    }

                    if notes_used == {
                        triad["root"],
                        triad["third"],
                        triad["fifth"]
                    }:

                        shape = [n1, n2, n3]

                        root_note = triad["root"]

                        if n1["note"] == root_note:

                            inversion = "root"

                        elif n2["note"] == root_note:

                            inversion = "first"

                        elif n3["note"] == root_note:

                            inversion = "second"

                        else:

                            inversion = "unknown"

                        shapes.append(
                            {
                                "notes": shape,
                                "inversion": inversion
                            }
                        )
    return shapes
