import pynini

class OrdinalVerbalizerFst:
    def __init__(self):
        mapping = pynini.string_map([
            ("1", "الأول"),
            ("2", "الثاني"),
            ("3", "الثالث"),
            ("4", "الرابع"),
            ("5", "الخامس"),
            ("6", "السادس"),
            ("7", "السابع"),
            ("8", "الثامن"),
            ("9", "التاسع"),
        ])
        prefix = pynini.cross('ordinal { integer: "', "")
        suffix = pynini.cross('" }', "")
        self.fst = (prefix + mapping + suffix).optimize()
