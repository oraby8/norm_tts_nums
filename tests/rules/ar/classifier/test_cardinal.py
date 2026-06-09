import pytest
import pynini
from pynumber_ar.rules.ar.classifier.cardinal import CardinalFst

@pytest.fixture(scope="module")
def cardinal_fst():
    return CardinalFst().fst

@pytest.mark.parametrize("input_str, expected_output", [
    ("123", 'cardinal { integer: "123" }'),
    ("0", 'cardinal { integer: "0" }'),
    ("9876543210", 'cardinal { integer: "9876543210" }'),
])
def test_ar_cardinal_classifier_positive(cardinal_fst, input_str, expected_output):
    output = pynini.shortestpath(input_str @ cardinal_fst).string()
    assert output == expected_output

@pytest.mark.parametrize("input_str", [
    "abc",
    "123a",
    " 0 ",
])
def test_ar_cardinal_classifier_negative(cardinal_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ cardinal_fst).string()
