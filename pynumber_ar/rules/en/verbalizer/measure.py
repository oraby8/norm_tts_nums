import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.en.verbalizer.cardinal import CardinalVerbalizerFst

class MeasureVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        cardinal = CardinalVerbalizerFst()
        numbers_fst = cardinal.numbers_fst
        
        delete_prefix = pynini.cross('measure { percent: "', "")
        percent_suffix = pynini.cross('" }', " percent")
        
        self.fst = pynini.optimize(delete_prefix + numbers_fst + percent_suffix)
