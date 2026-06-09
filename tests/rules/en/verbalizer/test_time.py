import pynini
import pytest
from pynumber_ar.rules.en.verbalizer.time import TimeVerbalizerFst

@pytest.fixture(scope="module")
def verbalizer_fst():
    return TimeVerbalizerFst().fst

@pytest.mark.parametrize(
    "input_str, expected",
    [
        ('time { hours: "10" minutes: "30" }', "ten thirty"),
        ('time { hours: "01" minutes: "05" }', "one o five"),
        ('time { hours: "12" minutes: "00" }', "twelve o'clock"),
        ('time { hours: "00" minutes: "00" }', "zero o'clock"),
        ('time { hours: "23" minutes: "59" }', "twenty three fifty nine"),
    ]
)
def test_en_time_verbalizer_positive(verbalizer_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ verbalizer_fst).string()
    assert output == expected
