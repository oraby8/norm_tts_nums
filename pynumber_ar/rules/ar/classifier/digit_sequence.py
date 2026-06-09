import pynini
from pynumber_ar.graph_fst import GraphFst

class DigitSequenceFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        digit = pynini.union(*"0123456789")
        
        phone = (
            pynini.cross("", 'digit_sequence { value: "')
            + pynini.closure(digit, 10, 15)
            + pynini.cross("", '" mode: "phone" }')
        )
        order_id = (
            pynini.cross("", 'digit_sequence { value: "')
            + pynini.cross("000", "000")
            + pynini.closure(digit, 3, 3)
            + pynini.cross("", '" mode: "order" }')
        )
        short_zero = (
            pynini.cross("", 'digit_sequence { value: "')
            + pynini.cross("00", "00")
            + pynini.closure(digit, 2, 4)
            + pynini.cross("", '" mode: "short_zero" }')
        )

        self.fst = pynini.optimize(phone | order_id | short_zero)
