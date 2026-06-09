import pynini
import pytest
from pynumber_ar.rules.en.classifier.cardinal import CardinalFst

@pytest.fixture(scope="module")
def classifier_fst():
    classifier = CardinalFst()
    return classifier.fst

@pytest.mark.parametrize("input_str,expected_output", [
    ("123", 'cardinal { integer: "123" }'),
    ("0", 'cardinal { integer: "0" }'),
    ("999999999", 'cardinal { integer: "999999999" }'),
])
def test_en_cardinal_classifier_positive(classifier_fst, input_str, expected_output):
    output = pynini.shortestpath(input_str @ classifier_fst).string()
    assert output == expected_output

@pytest.mark.parametrize("invalid_str", [
    "abc",
    "",
    "12a3",
    " 123 ",
])
def test_en_cardinal_classifier_negative(classifier_fst, invalid_str):
    with pytest.raises(pynini.FstOpError):
        # Depending on the version of pynini and how it fails, shortestpath might raise
        # or @ operator might fail. Typically it's the .string() call on an empty FST that raises.
        output = (invalid_str @ classifier_fst)
        pynini.shortestpath(output).string()
