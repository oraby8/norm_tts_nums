import pynini
import pytest
from pynumber_ar.rules.ar.classifier.currency import CurrencyFst

@pytest.fixture(scope="module")
def classifier_fst():
    classifier = CurrencyFst()
    return classifier.fst

@pytest.mark.parametrize("input_str,expected_output", [
    ("5$", 'currency { integer_part: "5" currency: "$" }'),
    ("50 درهم", 'currency { integer_part: "50" currency: "درهم" }'),
    ("5.50$", 'currency { integer_part: "5" fractional_part: "50" currency: "$" }'),
    ("5٫50$", 'currency { integer_part: "5" fractional_part: "50" currency: "$" }'),
    ("5,50$", 'currency { integer_part: "5" fractional_part: "50" currency: "$" }'),
    ("50.75 درهم", 'currency { integer_part: "50" fractional_part: "75" currency: "درهم" }'),
    ("275,000 درهم", 'currency { integer_part: "275000" currency: "درهم" }'),
    ("48,500 درهم", 'currency { integer_part: "48500" currency: "درهم" }'),
])
def test_ar_currency_classifier_positive(classifier_fst, input_str, expected_output):
    output = pynini.shortestpath(input_str @ classifier_fst).string()
    assert output == expected_output

@pytest.mark.parametrize("invalid_str", [
    "5",
    "$",
    "$5",
    "abc$",
])
def test_ar_currency_classifier_negative(classifier_fst, invalid_str):
    with pytest.raises(pynini.FstOpError):
        output = (invalid_str @ classifier_fst)
        pynini.shortestpath(output).string()
