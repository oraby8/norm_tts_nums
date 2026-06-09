import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.en.verbalizer.cardinal import CardinalVerbalizerFst

class DecimalVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        zero = pynini.cross("0", "zero")
        digits = pynini.string_map([
            ("1", "one"), ("2", "two"), ("3", "three"), ("4", "four"), 
            ("5", "five"), ("6", "six"), ("7", "seven"), ("8", "eight"), ("9", "nine")
        ])
        
        any_digit_spoken = zero | digits
        
        delete_int_prefix = pynini.cross('decimal { integer_part: "', "")
        convert_point = pynini.cross('" fractional_part: "', " point ")
        delete_suffix = pynini.cross('" }', "")
        
        # Fraction digits are spoken individually: "14" -> "one four"
        # We need a space between fraction digits
        frac_digits = any_digit_spoken + pynini.closure(pynini.cross("", " ") + any_digit_spoken)
        
        # Delegate integer part to Cardinal FST's core logic
        int_part = CardinalVerbalizerFst().numbers_fst
        
        self.fst = pynini.optimize(delete_int_prefix + int_part + convert_point + frac_digits + delete_suffix)
