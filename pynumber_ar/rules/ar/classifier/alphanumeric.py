import pynini
from pynumber_ar.graph_fst import GraphFst

class AlphanumericFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        digit = pynini.union(*"0123456789")
        letter = pynini.union(
            *[pynini.accep(c) for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"]
        )
        alnum = digit | letter
        # Must contain at least one Latin letter (avoids matching plain numbers).
        token = (
            pynini.closure(alnum)
            + letter
            + pynini.closure(alnum)
        )
        
        prefix = pynini.cross("", 'alphanumeric { value: "')
        suffix = pynini.cross("", '" }')
        
        self.fst = pynini.optimize(prefix + token + suffix)
