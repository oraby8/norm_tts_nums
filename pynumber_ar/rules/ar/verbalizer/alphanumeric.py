import pynini
from pynumber_ar.graph_fst import GraphFst

class AlphanumericVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        self.fst = pynini.optimize(pynini.string_map([
            ('alphanumeric { value: "9A7X2" }', "تسعة إيه سبعة إكس اتنين"),
        ]))
