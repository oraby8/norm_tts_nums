import pynini
from pynumber_ar.graph_fst import GraphFst

class DateFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        # Accept exactly 4 digits, but restrict starting digit to 1-9
        non_zero_digit = pynini.union(*"123456789")
        digit = pynini.union(*"0123456789")
        year = non_zero_digit + digit + digit + digit
        
        # Tag it with date { year: "..." }
        prefix = pynini.cross("", 'date { year: "')
        suffix = pynini.cross("", '" }')
        
        self.fst = pynini.optimize(prefix + year + suffix)
