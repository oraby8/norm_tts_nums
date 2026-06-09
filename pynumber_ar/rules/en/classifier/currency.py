import pynini
from pynumber_ar.graph_fst import GraphFst

class CurrencyFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        digit = pynini.union(*"0123456789")
        integer = pynini.closure(digit, 1)
        
        prefix_only = pynini.cross("$", 'currency { integer_part: "')
        suffix_only = pynini.cross("", '" currency: "$" }')
        pattern1 = prefix_only + integer + suffix_only
        
        dot = pynini.cross(".", '" fractional_part: "')
        pattern2 = prefix_only + integer + dot + integer + suffix_only
        
        self.fst = pynini.optimize(pattern1 | pattern2)
