import pynini
import pytest
from pynumber_ar.rules.ar.classifier.date import DateFst

@pytest.fixture(scope="module")
def classifier_fst():
    classifier = DateFst()
    return classifier.fst

@pytest.mark.parametrize("input_str,expected_output", [
    ("2026/05/17", 'date { year: "2026" month: "05" day: "17" }'),
])
def test_ar_date_classifier_positive(classifier_fst, input_str, expected_output):
    output = pynini.shortestpath(input_str @ classifier_fst).string()
    assert output == expected_output

@pytest.mark.parametrize("invalid_str", [
    "abc",
    "",
    "1999",
    "2023",
])
def test_ar_date_classifier_negative(classifier_fst, invalid_str):
    with pytest.raises(pynini.FstOpError):
        output = (invalid_str @ classifier_fst)
        pynini.shortestpath(output).string()
