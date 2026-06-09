import pynini
import pytest
from pynumber_ar.rules.en.classifier.currency import CurrencyFst

@pytest.fixture(scope="module")
def classifier_fst():
    classifier = CurrencyFst()
    return classifier.fst

@pytest.mark.parametrize("input_str,expected_output", [
    ("$5", 'currency { integer_part: "5" currency: "$" }'),
    ("$5.50", 'currency { integer_part: "5" fractional_part: "50" currency: "$" }'),
])
def test_en_currency_classifier_positive(classifier_fst, input_str, expected_output):
    output = pynini.shortestpath(input_str @ classifier_fst).string()
    assert output == expected_output

@pytest.mark.parametrize("invalid_str", [
    "5",
    "$",
    "5$",
    "abc$",
])
def test_en_currency_classifier_negative(classifier_fst, invalid_str):
    with pytest.raises(pynini.FstOpError):
        output = (invalid_str @ classifier_fst)
        pynini.shortestpath(output).string()
