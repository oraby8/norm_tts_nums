import pynini
from pynumber_ar.graph_fst import GraphFst
from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst
from pynumber_ar.rules.ar.verbalizer.fields import field_number_fst

class DateVerbalizerFst(GraphFst):
    def __init__(self, dialect: str = "egy", rules_dir: str | None = None):
        super().__init__()
        cardinal = CardinalVerbalizerFst(dialect=dialect, rules_dir=rules_dir)
        numbers_fst = cardinal.numbers_fst
        day_fst = field_number_fst(numbers_fst)
        month_fst = field_number_fst(numbers_fst)

        slash_dmy = (
            pynini.cross('date { day: "', "")
            + day_fst
            + pynini.cross('" month: "', " ")
            + month_fst
            + pynini.cross('" year: "', " ")
            + numbers_fst
            + pynini.cross('" }', "")
        )
        slash_ymd = (
            pynini.cross('date { year: "', "")
            + numbers_fst
            + pynini.cross('" month: "', " ")
            + month_fst
            + pynini.cross('" day: "', " ")
            + day_fst
            + pynini.cross('" }', "")
        )
        year_only = (
            pynini.cross('date { year: "', "")
            + numbers_fst
            + pynini.cross('" }', "")
        )
        self.fst = pynini.optimize(slash_dmy | slash_ymd | year_only)
