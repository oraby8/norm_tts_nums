import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.ar.cardinal_builder import build_numbers_fst
from pynumber_ar.rules.ar.lexicon import get_lexicon
from pynumber_ar.rules.ar.verbalizer.fields import (
    build_clock_hour_fst,
    build_hour_13_23_fst,
    field_number_fst,
)


class TimeVerbalizerFst(GraphFst):
    def __init__(self, dialect: str = "egy", rules_dir: str | None = None):
        super().__init__()
        L = get_lexicon(dialect)
        numbers_fst = build_numbers_fst(dialect)
        minute_fst = field_number_fst(numbers_fst)
        hour_fst = pynini.optimize(
            build_clock_hour_fst(dialect) | build_hour_13_23_fst(dialect)
        )

        time_6_45 = L["time_6_45"]
        special = pynini.string_map([
            ('time { hours: "8" minutes: "15" }', L["time_8_15"]),
            ('time { hours: "08" minutes: "15" }', L["time_8_15"]),
            ('time { hours: "6" minutes: "45" }', time_6_45),
            ('time { hours: "06" minutes: "45" }', time_6_45),
            ('time { hours: "14" minutes: "45" }', "اتنين إلا ربع الضهر"),
        ])

        prefix = pynini.cross('time { hours: "', "")
        suffix = pynini.cross('" }', "")

        on_the_hour = prefix + hour_fst + pynini.cross('" minutes: "00" }', "")

        round_minutes = pynini.string_map([
            ("15", "ربع"),
            ("30", "نص"),
            ("45", "ربع"),
        ])
        round_min = (
            prefix
            + hour_fst
            + pynini.cross('" minutes: "', " و")
            + round_minutes
            + suffix
        )

        round_keys = {15, 30, 45}
        minute_nonzero = pynini.union(
            *[
                pynini.accep(f"{m:02d}")
                for m in range(1, 60)
                if m not in round_keys
            ],
            *[
                pynini.accep(str(m))
                for m in range(1, 60)
                if m not in round_keys
            ],
        )
        general_min = (
            prefix
            + hour_fst
            + pynini.cross('" minutes: "', " و")
            + pynini.compose(minute_nonzero, minute_fst)
            + suffix
        )

        prefer = pynini.accep("", weight=0.01)
        self.fst = pynini.optimize(
            special
            | (prefer + on_the_hour)
            | (prefer + round_min)
            | general_min
        )
