import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.ar.cardinal_builder import build_digit_fst
from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst
from pynumber_ar.rules.registry import get_decimal_fractions


def _fraction_overrides(rules_dir: str | None) -> pynini.Fst | None:
    fracs = get_decimal_fractions(rules_dir)
    if not fracs:
        return None
    return pynini.union(*[pynini.cross(k, v) for k, v in fracs.items()])


class DecimalVerbalizerFst(GraphFst):
    def __init__(self, dialect: str = "egy", rules_dir: str | None = None):
        super().__init__()
        digit_spoken = build_digit_fst(dialect)
        cardinal = CardinalVerbalizerFst(dialect=dialect, rules_dir=rules_dir)
        numbers_fst = cardinal.numbers_fst
        delete_int_prefix = pynini.cross('decimal { integer_part: "', "")
        convert_point = pynini.cross('" fractional_part: "', " فاصلة ")
        delete_suffix = pynini.cross('" }', "")
        frac_digits = digit_spoken + pynini.closure(
            pynini.cross("", " ") + digit_spoken
        )
        overrides = _fraction_overrides(rules_dir)
        frac_part = numbers_fst | frac_digits
        if overrides is not None:
            frac_part = overrides | frac_part
        self.fst = pynini.optimize(
            delete_int_prefix
            + numbers_fst
            + convert_point
            + frac_part
            + delete_suffix
        )
