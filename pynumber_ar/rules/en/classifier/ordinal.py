# pynumber_ar/rules/en/classifier/ordinal.py
import pynini
from pynumber_ar.graph_fst import GraphFst

class OrdinalFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        digit = pynini.union(*"0123456789")
        integer = pynini.closure(digit, 1)
        
        suffixes = pynini.union("st", "nd", "rd", "th")
        
        prefix = pynini.cross("", 'ordinal { integer: "')
        suffix = pynini.cross(suffixes, '" }')
        
        self.fst = pynini.optimize(prefix + integer + suffix)
