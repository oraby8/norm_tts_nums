import pynini
from pynumber_ar.graph_fst import GraphFst

class DecimalFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        digit = pynini.union(*"0123456789")
        integer = pynini.closure(digit, 1)
        
        int_prefix = pynini.cross("", 'decimal { integer_part: "')
        point_cross = pynini.cross(".", '" fractional_part: "') | pynini.cross("،", '" fractional_part: "')
        suffix = pynini.cross("", '" }')
        
        self.fst = pynini.optimize(int_prefix + integer + point_cross + integer + suffix)
