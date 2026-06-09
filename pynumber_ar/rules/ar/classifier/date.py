import pynini
from pynumber_ar.graph_fst import GraphFst

class DateFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        digit = pynini.union(*"0123456789")
        day = digit + digit
        month = digit + digit
        year = pynini.union(*"0123456789") + digit + digit + digit
        
        slash_date = (
            pynini.cross("", 'date { year: "')
            + year
            + pynini.cross("/", '" month: "')
            + month
            + pynini.cross("/", '" day: "')
            + day
            + pynini.cross("", '" }')
        )
        
        self.fst = pynini.optimize(slash_date)
