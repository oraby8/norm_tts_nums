import pynini
from pynumber_ar.graph_fst import GraphFst

class OrdinalVerbalizerFst(GraphFst):
    def __init__(self):
        super().__init__()
        
        # Simple mapping for 1-9 for now
        # TODO: Expand logic to handle teens, tens, and hundreds in future iterations
        digit_map = pynini.string_map([
            ("1", "first"), ("2", "second"), ("3", "third"), ("4", "fourth"), 
            ("5", "fifth"), ("6", "sixth"), ("7", "seventh"), ("8", "eighth"), ("9", "ninth")
        ])
        
        delete_prefix = pynini.cross('ordinal { integer: "', "")
        delete_suffix = pynini.cross('" }', "")
        
        self.fst = pynini.optimize(delete_prefix + digit_map + delete_suffix)
