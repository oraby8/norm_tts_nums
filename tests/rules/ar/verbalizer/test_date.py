import pynini
import pytest
from pynumber_ar.rules.ar.verbalizer.date import DateVerbalizerFst

@pytest.fixture(scope="module")
def verbalizer_fst():
    return DateVerbalizerFst().fst

@pytest.mark.parametrize(
    "input_str, expected",
    [
        (
            'date { day: "17" month: "05" year: "2026" }',
            "سبعتاشر خمسة ألفين وستة وعشرين",
        ),
    ]
)
def test_ar_date_verbalizer_positive(verbalizer_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ verbalizer_fst).string()
    assert output == expected
