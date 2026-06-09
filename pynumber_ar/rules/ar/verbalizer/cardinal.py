import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.ar.cardinal_builder import build_numbers_fst

class CardinalVerbalizerFst(GraphFst):
    def __init__(self, dialect: str = "egy", rules_dir: str | None = None):
        super().__init__()
        self.dialect = dialect
        self.rules_dir = rules_dir
        self.numbers_fst = build_numbers_fst(dialect, rules_dir=rules_dir)
        delete_prefix = pynini.cross('cardinal { integer: "', "")
        delete_suffix = pynini.cross('" }', "")
        self.fst = pynini.optimize(delete_prefix + self.numbers_fst + delete_suffix)
