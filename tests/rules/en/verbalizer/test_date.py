import pynini
import pytest
from pynumber_ar.rules.en.verbalizer.date import DateVerbalizerFst

@pytest.fixture(scope="module")
def verbalizer_fst():
    return DateVerbalizerFst().fst

@pytest.mark.parametrize(
    "input_str, expected",
    [
        ('date { year: "1999" }', "nineteen ninety nine"),
        ('date { year: "2005" }', "two thousand five"),
        ('date { year: "1000" }', "ten hundred"),
        ('date { year: "1900" }', "nineteen hundred"),
        ('date { year: "1905" }', "nineteen o five"),
    ]
)
def test_en_date_verbalizer_positive(verbalizer_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ verbalizer_fst).string()
    assert output == expected

@pytest.mark.parametrize(
    "input_str",
    [
        'date { month: "5" }',  
    ]
)
def test_en_date_verbalizer_negative(verbalizer_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ verbalizer_fst).string()
