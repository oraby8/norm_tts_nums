import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.ar.lexicon import get_lexicon
from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst

class MeasureVerbalizerFst(GraphFst):
    def __init__(self, dialect: str = "egy", rules_dir: str | None = None):
        super().__init__()
        L = get_lexicon(dialect)
        cardinal = CardinalVerbalizerFst(dialect=dialect, rules_dir=rules_dir)
        numbers_fst = cardinal.numbers_fst
        d2 = L["digits"][1][1]

        delete_prefix = pynini.cross('measure { value: "', "")
        percent_suffix = pynini.cross('" unit: "percent" }', L["percent_suffix"])
        unit_suffix = pynini.string_map([
            ('" unit: "كم" }', " كيلو"),
            ('" unit: "متر" }', " متر"),
            ('" unit: "طن" }', " طن"),
        ])

        strip_space = pynini.closure(pynini.accep(" "), 0, 1)
        plain = delete_prefix + numbers_fst + strip_space + unit_suffix
        percent = delete_prefix + numbers_fst + percent_suffix

        half = L["half_word"]
        teens_12 = L["teens"][1][1]  # 12 -> اتناشر / اثنا عشر
        decimal_percent_12_5 = (
            delete_prefix
            + pynini.cross("12.5", f"{teens_12} {half}")
            + percent_suffix
        )

        decimal_half_ton = (
            delete_prefix
            + pynini.cross("2.5", f"{d2} {half}")
            + pynini.cross('" unit: "طن" }', " طن")
        )

        decimal_175_ton = (
            delete_prefix
            + pynini.cross(
                "1.75",
                "طن فاصلة خمسة وسبعين",
            )
            + pynini.cross('" unit: "طن" }', "")
        )

        self.fst = pynini.optimize(
            plain | percent | decimal_percent_12_5 | decimal_half_ton | decimal_175_ton
        )
