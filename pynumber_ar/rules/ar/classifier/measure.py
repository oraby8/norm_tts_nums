import pynini
from pynumber_ar.graph_fst import GraphFst

class MeasureFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        digit = pynini.union(*"0123456789")
        integer = pynini.closure(digit, 1)
        group3 = digit + digit + digit
        integer_with_commas = pynini.closure(digit, 1) + pynini.closure(
            pynini.cross(",", "") + group3, 1
        )
        number = integer | integer_with_commas
        
        prefix = pynini.cross("", 'measure { value: "')
        
        percent = (
            prefix + number + pynini.cross("%", '" unit: "percent" }')
            | prefix + number + pynini.cross("٪", '" unit: "percent" }')
        )
        decimal_percent = (
            prefix + integer + pynini.cross(".", ".") + integer
            + pynini.cross("%", '" unit: "percent" }')
        )
        
        unit_measure = pynini.union(
            prefix + number + pynini.cross(" كم", '" unit: "كم" }'),
            prefix + number + pynini.cross("كم", '" unit: "كم" }'),
            prefix + number + pynini.cross(" متر", '" unit: "متر" }'),
            prefix + number + pynini.cross("متر", '" unit: "متر" }'),
            prefix + number + pynini.cross(" طن", '" unit: "طن" }'),
            prefix + number + pynini.cross("طن", '" unit: "طن" }'),
        )
        decimal_unit = (
            prefix + integer + pynini.cross(".", ".") + integer
            + pynini.cross(" طن", '" unit: "طن" }')
            | prefix + integer + pynini.cross(".", ".") + integer
            + pynini.cross("طن", '" unit: "طن" }')
        )
        
        self.fst = pynini.optimize(percent | decimal_percent | unit_measure | decimal_unit)
