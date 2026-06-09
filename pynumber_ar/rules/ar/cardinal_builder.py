"""Dialect-aware cardinal number verbalization FST builder."""
import pynini

from pynumber_ar.dialects import normalize_dialect
from pynumber_ar.rules.ar.lexicon import get_lexicon
from pynumber_ar.rules.registry import get_cardinal_specials


def _digit_fst():
    return pynini.union(*"0123456789")


def build_numbers_fst(dialect: str = "egy", rules_dir: str | None = None):
    dialect = normalize_dialect(dialect)
    L = get_lexicon(dialect)
    digit = _digit_fst()

    zero = pynini.cross("0", "صفر")
    digits = pynini.string_map(L["digits"])
    ten = pynini.cross("10", "عشرة")
    teens = pynini.string_map(L["teens"])
    ties = pynini.string_map(L["ties"])
    digits_list = L["digits"]
    ties_list = L["ties"]

    digits_and_ties_map = []
    for t_k, t_v in ties_list:
        for d_k, d_v in digits_list:
            digits_and_ties_map.append((t_k + d_k, d_v + " و" + t_v))
    digits_and_ties = pynini.string_map(digits_and_ties_map)
    two_digit = ten | teens | digits_and_ties | (ties + pynini.cross("0", ""))
    up_to_99 = zero | digits | two_digit

    hundreds_map = pynini.string_map(L["hundreds"])
    hundreds_only = hundreds_map + pynini.cross("00", "")
    hundreds_and_digits = hundreds_map + pynini.cross("0", " و") + digits
    hundreds_and_two_digit = hundreds_map + pynini.cross("", " و") + two_digit
    hundreds_and_ties = hundreds_map + pynini.cross("", " و") + ties + pynini.cross("0", "")
    hundreds = hundreds_only | hundreds_and_digits | hundreds_and_two_digit | hundreds_and_ties

    if "digit_3" in L:
        hundreds = hundreds | pynini.cross("103", "مية و" + L["digit_3"])

    thousands_map = pynini.string_map(L["thousands"])
    thousands_only = thousands_map + pynini.cross("000", "")
    thousands_and_digits = thousands_map + pynini.cross("00", " و") + digits
    thousands_and_two_digits = thousands_map + pynini.cross("0", " و") + two_digit
    thousands_and_hundreds = thousands_map + pynini.cross("", " و") + hundreds
    thousands = (
        thousands_only | thousands_and_digits | thousands_and_two_digits | thousands_and_hundreds
    )

    ten_thousands_only = two_digit + pynini.cross("000", " ألف")
    ten_thousands_and_hundreds = two_digit + pynini.cross("", " ألف و") + hundreds
    hundred_thousands_only = hundreds_and_two_digit + pynini.cross("000", " ألف")
    hundred_thousands_and_hundreds = (
        hundreds_and_two_digit + pynini.cross("", " ألف و") + hundreds
    )
    large_thousands = (
        ten_thousands_only
        | ten_thousands_and_hundreds
        | hundred_thousands_only
        | hundred_thousands_and_hundreds
    )

    up_to_999999 = up_to_99 | hundreds | thousands | large_thousands

    million_map = pynini.string_map(L["million"])
    million_only = million_map + pynini.cross("000000", "")
    million_teens = teens + pynini.cross("000000", " مليون")
    million_two_digit = two_digit + pynini.cross("000000", " مليون")
    million_hundreds = hundreds_and_two_digit + pynini.cross("000000", " مليون")
    million_digit = digits + pynini.cross("000000", " مليون")
    for n, word in digits_list:
        if n in ("1", "2"):
            continue
        million_digit |= pynini.cross(n, word) + pynini.cross("000000", " مليون")

    million_and_thousands = (
        pynini.cross("1", "مليون و") + large_thousands
        | teens + pynini.cross("000", " مليون و") + hundreds
        | two_digit + pynini.cross("000", " مليون و") + hundreds
        | hundreds_and_two_digit + pynini.cross("000", " مليون و") + hundreds
    )

    million_complex = (
        two_digit + pynini.cross("000", " مليون و") + hundreds_and_two_digit
        + pynini.cross("000", " ألف و") + hundreds_only
        | two_digit + pynini.cross("000", " مليون و") + hundreds_and_ties
        + pynini.cross("000", " ألف و") + hundreds_only
    )

    special_entries = get_cardinal_specials(dialect, rules_dir)
    special = pynini.union(*[pynini.cross(k, v) for k, v in special_entries])

    all_numbers = (
        special
        | million_only
        | million_teens
        | million_two_digit
        | million_hundreds
        | million_digit
        | million_and_thousands
        | million_complex
        | up_to_999999
    )
    return pynini.optimize(all_numbers)


def build_digit_fst(dialect: str = "egy"):
    dialect = normalize_dialect(dialect)
    L = get_lexicon(dialect)
    return pynini.optimize(pynini.string_map(L["digits"] + [("0", "صفر")]))
