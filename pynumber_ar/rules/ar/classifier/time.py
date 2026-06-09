import pynini
from pynumber_ar.graph_fst import GraphFst

class TimeFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        digit = pynini.union(*"0123456789")
        hour_1 = digit
        hour_01 = pynini.union("0", "1") + digit
        hour_2 = pynini.accep("2") + pynini.union(*"0123")
        hours = hour_1 | hour_01 | hour_2
        
        minute_tens = pynini.union(*"012345")
        minutes = minute_tens + digit
        
        prefix = pynini.cross("", 'time { hours: "')
        colon = pynini.cross(":", '" minutes: "')
        suffix = pynini.cross("", '" }')
        
        self.fst = pynini.optimize(prefix + hours + colon + minutes + suffix)
