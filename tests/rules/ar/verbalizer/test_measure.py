import pynini
import pytest
from pynumber_ar.rules.ar.verbalizer.measure import MeasureVerbalizerFst

@pytest.fixture(scope="module")
def measure_fst():
    return MeasureVerbalizerFst().fst

@pytest.mark.parametrize(
    "input_str, expected",
    [
        ('measure { value: "50" unit: "percent" }', "خمسين في المية"),
        ('measure { value: "100" unit: "percent" }', "مية في المية"),
        ('measure { value: "0" unit: "percent" }', "صفر في المية"),
        ('measure { value: "12.5" unit: "percent" }', "اتناشر ونص في المية"),
        ('measure { value: "120" unit: "كم" }', "مية وعشرين كيلو"),
    ]
)
def test_ar_measure_verbalizer_positive(measure_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ measure_fst).string()
    assert output == expected

@pytest.mark.parametrize(
    "input_str",
    [
        ('measure { invalid: "50" }'),
    ]
)
def test_ar_measure_verbalizer_negative(measure_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ measure_fst).string()
