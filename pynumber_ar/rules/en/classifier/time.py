import pynini
from pynumber_ar.graph_fst import GraphFst

class TimeFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        hour_01 = pynini.union("0", "1") + pynini.union(*"0123456789")
        hour_2 = pynini.accep("2") + pynini.union(*"0123")
        hours = hour_01 | hour_2
        
        minutes = pynini.union(*"012345") + pynini.union(*"0123456789")
        
        prefix = pynini.cross("", 'time { hours: "')
        colon = pynini.cross(":", '" minutes: "')
        suffix = pynini.cross("", '" }')
        
        self.fst = pynini.optimize(prefix + hours + colon + minutes + suffix)
