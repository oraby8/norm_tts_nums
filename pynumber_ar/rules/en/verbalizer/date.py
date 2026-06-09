import pynini
from pynumber_ar.graph_fst import GraphFst

class DateVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        digits = pynini.string_map([
            ("1", "one"), ("2", "two"), ("3", "three"), ("4", "four"), 
            ("5", "five"), ("6", "six"), ("7", "seven"), ("8", "eight"), ("9", "nine")
        ])
        
        teens = pynini.string_map([
            ("10", "ten"), ("11", "eleven"), ("12", "twelve"),
            ("13", "thirteen"), ("14", "fourteen"), ("15", "fifteen"), 
            ("16", "sixteen"), ("17", "seventeen"), ("18", "eighteen"), ("19", "nineteen")
        ])
        
        ties = pynini.string_map([
            ("2", "twenty"), ("3", "thirty"), ("4", "forty"), ("5", "fifty"),
            ("6", "sixty"), ("7", "seventy"), ("8", "eighty"), ("9", "ninety")
        ])
        
        ties_and_digits = ties + pynini.cross("", " ") + digits
        two_digit = teens | ties_and_digits | (ties + pynini.cross("0", ""))
        
        # 00 -> hundred
        hundred_suffix = pynini.cross("00", "hundred")
        
        # 01 - 09 -> o + digit
        o_suffix = pynini.cross("0", "o ") + digits
        
        # 10 - 99 -> two_digit
        
        # Combine suffixes
        suffix = hundred_suffix | o_suffix | two_digit
        
        general_year = two_digit + pynini.cross("", " ") + suffix
        
        # Filter out 2000-2009 from general_year to avoid ambiguity
        any_str = pynini.closure(pynini.union(*"0123456789"))
        two_thousands = pynini.union(*[str(i) for i in range(2000, 2010)])
        valid_general_input = pynini.difference(any_str, two_thousands)
        
        general_year = pynini.compose(valid_general_input, general_year)
        
        # Handle 2000 - 2009 specifically
        two_thousand = pynini.cross("2000", "two thousand")
        two_thousand_to_2009 = pynini.cross("200", "two thousand ") + digits
        
        year_verbalizer = two_thousand | two_thousand_to_2009 | general_year
        
        delete_prefix = pynini.cross('date { year: "', "")
        delete_suffix = pynini.cross('" }', "")
        
        self.fst = pynini.optimize(delete_prefix + year_verbalizer + delete_suffix)
