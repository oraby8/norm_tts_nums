import pynini
import pytest
from pynumber_ar.rules.ar.classifier.measure import MeasureFst

@pytest.fixture(scope="module")
def classifier_fst():
    classifier = MeasureFst()
    return classifier.fst

@pytest.mark.parametrize("input_str,expected_output", [
    ("50%", 'measure { value: "50" unit: "percent" }'),
    ("100%", 'measure { value: "100" unit: "percent" }'),
    ("0%", 'measure { value: "0" unit: "percent" }'),
    ("50٪", 'measure { value: "50" unit: "percent" }'),
    ("12.5%", 'measure { value: "12.5" unit: "percent" }'),
    ("120 كم", 'measure { value: "120" unit: "كم" }'),
])
def test_ar_measure_classifier_positive(classifier_fst, input_str, expected_output):
    output = pynini.shortestpath(input_str @ classifier_fst).string()
    assert output == expected_output

@pytest.mark.parametrize("invalid_str", [
    "50",
    "%",
    "٪",
    "abc٪",
])
def test_ar_measure_classifier_negative(classifier_fst, invalid_str):
    with pytest.raises(pynini.FstOpError):
        output = (invalid_str @ classifier_fst)
        pynini.shortestpath(output).string()
