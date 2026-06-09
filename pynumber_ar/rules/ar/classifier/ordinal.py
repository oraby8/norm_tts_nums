import pynini

class OrdinalFst:
    def __init__(self):
        digits = pynini.union(*"123456789")
        prefix = pynini.cross("الـ ", 'ordinal { integer: "')
        suffix = pynini.cross("", '" }')
        self.fst = (prefix + digits + suffix).optimize()
