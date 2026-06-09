"""Shared field parsers for Arabic TN verbalizers (WeTextProcessing-style decomposition)."""

from __future__ import annotations

import pynini


def field_number_fst(numbers_fst: pynini.Fst) -> pynini.Fst:
    """Verbalize 0–99 with optional leading zero (e.g. 03 → 3, 08 → 8)."""
    strip_zero = pynini.cross("0", "") + numbers_fst
    return pynini.optimize(numbers_fst | strip_zero)


def build_clock_hour_fst(dialect: str) -> pynini.Fst:
    """Spoken hour for 12-hour clock (1–12), with optional leading zero on 01–09."""
    from pynumber_ar.rules.ar.lexicon import get_lexicon

    L = get_lexicon(dialect)
    ones = pynini.string_map(L["digits"])
    ten = pynini.cross("10", L.get("ten", "عشرة"))
    eleven_twelve = pynini.string_map(
        [(k, v) for k, v in L["teens"] if k in ("11", "12")]
    )
    strip_zero = pynini.cross("0", "") + ones
    return pynini.optimize(ones | strip_zero | ten | eleven_twelve)


def build_hour_13_23_fst(dialect: str) -> pynini.Fst:
    """24-hour clock hours 13–23 via cardinal forms."""
    from pynumber_ar.rules.ar.cardinal_builder import build_numbers_fst

    numbers_fst = build_numbers_fst(dialect)
    hour_inputs = pynini.union(
        *[pynini.accep(str(h)) for h in range(13, 24)]
        + [pynini.accep(f"{h:02d}") for h in range(13, 24)]
    )
    return pynini.optimize(pynini.compose(hour_inputs, numbers_fst))
