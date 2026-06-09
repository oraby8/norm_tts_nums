import pynini
from pynumber_ar.graph_fst import GraphFst

class TimeVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        digits_1_9 = pynini.string_map([
            ("1", "one"), ("2", "two"), ("3", "three"), ("4", "four"), 
            ("5", "five"), ("6", "six"), ("7", "seven"), ("8", "eight"), ("9", "nine")
        ])
        
        teens = pynini.string_map([
            ("10", "ten"), ("11", "eleven"), ("12", "twelve"),
            ("13", "thirteen"), ("14", "fourteen"), ("15", "fifteen"), 
            ("16", "sixteen"), ("17", "seventeen"), ("18", "eighteen"), ("19", "nineteen")
        ])
        
        ties = pynini.string_map([
            ("2", "twenty"), ("3", "thirty"), ("4", "forty"), ("5", "fifty")
        ])
        
        ties_and_digits = ties + pynini.cross("", " ") + digits_1_9
        two_digit = teens | ties_and_digits | (ties + pynini.cross("0", ""))
        
        hours_map = pynini.string_map([
            ("00", "zero"), ("01", "one"), ("02", "two"), ("03", "three"),
            ("04", "four"), ("05", "five"), ("06", "six"), ("07", "seven"),
            ("08", "eight"), ("09", "nine")
        ]) | two_digit
        
        minutes_00 = pynini.cross("00", "o'clock")
        minutes_o_digit = pynini.cross("0", "o ") + digits_1_9
        minutes_other = two_digit
        
        minutes_map = minutes_00 | minutes_o_digit | minutes_other
        
        prefix = pynini.cross('time { hours: "', "")
        mid = pynini.cross('" minutes: "', " ")
        suffix = pynini.cross('" }', "")
        
        self.fst = pynini.optimize(prefix + hours_map + mid + minutes_map + suffix)
