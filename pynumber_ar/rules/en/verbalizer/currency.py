import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.en.verbalizer.cardinal import CardinalVerbalizerFst

class CurrencyVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        cardinal = CardinalVerbalizerFst()
        numbers_fst = cardinal.numbers_fst
        
        delete_prefix = pynini.cross('currency { integer_part: "', "")
        
        currency_map_int = pynini.string_map([
            ('" currency: "$" }', " dollars")
        ])
        
        currency_map_frac = pynini.string_map([
            ('" currency: "$" }', " cents")
        ])
        
        frac_separator = pynini.cross('" fractional_part: "', " dollars and ")
        
        int_only = delete_prefix + numbers_fst + currency_map_int
        int_and_frac = delete_prefix + numbers_fst + frac_separator + numbers_fst + currency_map_frac
        
        self.fst = pynini.optimize(int_only | int_and_frac)
