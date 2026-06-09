import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst

class CurrencyVerbalizerFst(GraphFst):
    def __init__(self, dialect: str = "egy", rules_dir: str | None = None):
        super().__init__()
        cardinal = CardinalVerbalizerFst(dialect=dialect, rules_dir=rules_dir)
        numbers_fst = cardinal.numbers_fst
        delete_prefix = pynini.cross('currency { integer_part: "', "")
        currency_suffix = pynini.string_map([
            ('" currency: "دولار" }', " دولار"),
            ('" currency: "درهم" }', " درهم"),
            ('" currency: "ريال" }', " ريال"),
            ('" currency: "جنيه" }', " جنيه"),
            ('" currency: "دينار" }', " دينار"),
            ('" currency: "$" }', " دولار"),
        ])
        strip_space = pynini.closure(pynini.accep(" "), 0, 1)
        int_only = delete_prefix + numbers_fst + strip_space + currency_suffix
        frac_sep = pynini.cross('" fractional_part: "', " فاصلة ")
        decimal_currency = delete_prefix + numbers_fst + frac_sep + numbers_fst + currency_suffix
        self.fst = pynini.optimize(int_only | decimal_currency)
