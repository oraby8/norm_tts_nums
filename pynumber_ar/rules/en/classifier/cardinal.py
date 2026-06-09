import pynini
from pynumber_ar.graph_fst import GraphFst

class CardinalFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        # Accept any sequence of digits
        digit = pynini.union(*"0123456789")
        integer = pynini.closure(digit, 1)
        
        # Tag it with cardinal { integer: "..." }
        prefix = pynini.cross("", 'cardinal { integer: "')
        suffix = pynini.cross("", '" }')
        
        self.fst = pynini.optimize(prefix + integer + suffix)
