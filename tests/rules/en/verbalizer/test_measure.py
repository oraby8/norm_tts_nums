import pynini
import pytest
from pynumber_ar.rules.en.verbalizer.measure import MeasureVerbalizerFst

@pytest.fixture(scope="module")
def measure_fst():
    return MeasureVerbalizerFst().fst

@pytest.mark.parametrize(
    "input_str, expected",
    [
        ('measure { percent: "50" }', "fifty percent"),
        ('measure { percent: "100" }', "one hundred percent"),
        ('measure { percent: "0" }', "zero percent"),
    ]
)
def test_en_measure_verbalizer_positive(measure_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ measure_fst).string()
    assert output == expected

@pytest.mark.parametrize(
    "input_str",
    [
        ('measure { invalid: "50" }'),
    ]
)
def test_en_measure_verbalizer_negative(measure_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ measure_fst).string()
