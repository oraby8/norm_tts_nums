import pynini
from pynumber_ar.graph_fst import GraphFst

class DecimalFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        digit = pynini.union(*"0123456789")
        integer = pynini.closure(digit, 1)
        
        int_prefix = pynini.cross("", 'decimal { integer_part: "')
        frac_prefix = pynini.cross(".", '" fractional_part: "')
        suffix = pynini.cross("", '" }')
        
        # Matches formats like "X.Y"
        self.fst = pynini.optimize(int_prefix + integer + frac_prefix + integer + suffix)
