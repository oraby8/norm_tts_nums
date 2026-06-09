import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.ar.cardinal_builder import build_digit_fst
from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst

class DigitSequenceVerbalizerFst(GraphFst):
    def __init__(self, dialect: str = "egy", rules_dir: str | None = None):
        super().__init__()
        digit_fst = build_digit_fst(dialect)
        cardinal = CardinalVerbalizerFst(dialect=dialect, rules_dir=rules_dir)
        numbers_fst = cardinal.numbers_fst

        prefix = pynini.cross('digit_sequence { value: "', "")
        phone_suffix = pynini.cross('" mode: "phone" }', "")
        order_suffix = pynini.cross('" mode: "order" }', "")
        short_zero_suffix = pynini.cross('" mode: "short_zero" }', "")

        phone_digits = digit_fst + pynini.closure(
            pynini.cross("", " ") + digit_fst
        )
        phone_general = prefix + phone_digits + phone_suffix

        order_prefix = prefix + pynini.cross("000", "صفر صفر صفر ")
        order_548 = order_prefix + pynini.cross("548", "خمسمية تمانية وأربعين") + order_suffix
        order_general = order_prefix + numbers_fst + order_suffix

        short_zero = (
            prefix
            + pynini.cross("00", "صفر صفر ")
            + numbers_fst
            + short_zero_suffix
        )

        self.fst = pynini.optimize(phone_general | order_548 | order_general | short_zero)
