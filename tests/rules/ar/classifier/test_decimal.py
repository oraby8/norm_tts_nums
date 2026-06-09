import pytest
import pynini
from pynumber_ar.rules.ar.classifier.decimal import DecimalFst

@pytest.fixture(scope="module")
def decimal_fst():
    classifier = DecimalFst()
    return classifier.fst

@pytest.mark.parametrize("input_str, expected", [
    ("3.14", 'decimal { integer_part: "3" fractional_part: "14" }'),
    ("3،14", 'decimal { integer_part: "3" fractional_part: "14" }'),
    ("0.5", 'decimal { integer_part: "0" fractional_part: "5" }'),
    ("100،99", 'decimal { integer_part: "100" fractional_part: "99" }')
])
def test_ar_decimal_classifier(decimal_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ decimal_fst).string()
    assert output == expected

@pytest.mark.parametrize("input_str", [
    ("3"),
    (".14"),
    ("،14"),
    ("3."),
    ("3،"),
    ("abc"),
])
def test_ar_decimal_classifier_negative(decimal_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ decimal_fst).string()
