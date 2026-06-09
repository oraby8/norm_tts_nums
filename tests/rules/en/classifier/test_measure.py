import pynini
import pytest
from pynumber_ar.rules.en.classifier.measure import MeasureFst

@pytest.fixture(scope="module")
def classifier_fst():
    classifier = MeasureFst()
    return classifier.fst

@pytest.mark.parametrize("input_str,expected_output", [
    ("50%", 'measure { percent: "50" }'),
    ("100%", 'measure { percent: "100" }'),
    ("0%", 'measure { percent: "0" }'),
])
def test_en_measure_classifier_positive(classifier_fst, input_str, expected_output):
    output = pynini.shortestpath(input_str @ classifier_fst).string()
    assert output == expected_output

@pytest.mark.parametrize("invalid_str", [
    "50",
    "%",
    "abc%",
    "50 %",
])
def test_en_measure_classifier_negative(classifier_fst, invalid_str):
    with pytest.raises(pynini.FstOpError):
        output = (invalid_str @ classifier_fst)
        pynini.shortestpath(output).string()
