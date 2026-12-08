from theory.scales import build_scale


def get_diatonic_triads(root):

    scale = build_scale(root, "major")

    return [

        ("I", scale[0], "major"),

        ("ii", scale[1], "minor"),

        ("iii", scale[2], "minor"),

        ("IV", scale[3], "major"),

        ("V", scale[4], "major"),

        ("vi", scale[5], "minor"),

        ("vii°", scale[6], "diminished")

    ]