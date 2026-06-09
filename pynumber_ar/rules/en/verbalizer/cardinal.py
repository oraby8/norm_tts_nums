import pynini
from pynumber_ar.graph_fst import GraphFst

class CardinalVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        # 0-9
        zero = pynini.cross("0", "zero")
        digits = pynini.string_map([
            ("1", "one"), ("2", "two"), ("3", "three"), ("4", "four"), 
            ("5", "five"), ("6", "six"), ("7", "seven"), ("8", "eight"), ("9", "nine")
        ])
        
        # 10-19
        teens = pynini.string_map([
            ("10", "ten"), ("11", "eleven"), ("12", "twelve"),
            ("13", "thirteen"), ("14", "fourteen"), ("15", "fifteen"), 
            ("16", "sixteen"), ("17", "seventeen"), ("18", "eighteen"), ("19", "nineteen")
        ])
        
        # 20, 30, ... 90
        ties = pynini.string_map([
            ("2", "twenty"), ("3", "thirty"), ("4", "forty"), ("5", "fifty"),
            ("6", "sixty"), ("7", "seventy"), ("8", "eighty"), ("9", "ninety")
        ])
        
        # Combine ties and digits: "2" + "1" -> "twenty one"
        # Optional digit part
        ties_and_digits = ties + pynini.cross("", " ") + digits
        two_digit = teens | ties_and_digits | (ties + pynini.cross("0", ""))
        
        # 1-99
        up_to_99 = zero | digits | two_digit
        
        # Hundreds
        hundreds_only = digits + pynini.cross("00", " hundred")
        hundreds_and_rest = digits + pynini.cross("0", " hundred ") + digits | \
                            digits + pynini.cross("", " hundred ") + two_digit
        
        hundreds = hundreds_only | hundreds_and_rest
        
        # 0-999
        all_numbers = up_to_99 | hundreds
        
        self.numbers_fst = pynini.optimize(all_numbers)
        
        delete_prefix = pynini.cross('cardinal { integer: "', "")
        delete_suffix = pynini.cross('" }', "")
        
        self.fst = pynini.optimize(delete_prefix + self.numbers_fst + delete_suffix)

