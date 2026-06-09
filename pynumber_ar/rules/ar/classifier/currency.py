import pynini
from pynumber_ar.graph_fst import GraphFst

class CurrencyFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        digit = pynini.union(*"0123456789")
        integer = pynini.closure(digit, 1)
        group3 = digit + digit + digit
        integer_with_thousands_commas = pynini.closure(digit, 1) + pynini.closure(
            pynini.cross(",", "") + group3, 1
        )
        
        prefix = pynini.cross("", 'currency { integer_part: "')
        suffix = pynini.union(
            pynini.cross(" دولار", '" currency: "دولار" }'),
            pynini.cross("دولار", '" currency: "دولار" }'),
            pynini.cross(" درهم", '" currency: "درهم" }'),
            pynini.cross("درهم", '" currency: "درهم" }'),
            pynini.cross(" ريال", '" currency: "ريال" }'),
            pynini.cross("ريال", '" currency: "ريال" }'),
            pynini.cross(" جنيه", '" currency: "جنيه" }'),
            pynini.cross("جنيه", '" currency: "جنيه" }'),
            pynini.cross(" دينار", '" currency: "دينار" }'),
            pynini.cross("دينار", '" currency: "دينار" }'),
            pynini.cross("$", '" currency: "$" }'),
        )
        
        int_body = integer | integer_with_thousands_commas
        pattern_int = prefix + int_body + suffix
        
        frac_sep = pynini.cross(pynini.union(".", ",", "٫"), '" fractional_part: "')
        frac_part = digit + pynini.closure(digit, 0, 1)
        pattern_decimal = prefix + integer + frac_sep + frac_part + suffix
        
        self.fst = pynini.optimize(pattern_int | pattern_decimal)
