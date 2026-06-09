import pynini
import pytest
from pynumber_ar.rules.en.classifier.date import DateFst

@pytest.fixture(scope="module")
def classifier_fst():
    classifier = DateFst()
    return classifier.fst

@pytest.mark.parametrize("input_str,expected_output", [
    ("1999", 'date { year: "1999" }'),
    ("2005", 'date { year: "2005" }'),
    ("2023", 'date { year: "2023" }'),
    ("1000", 'date { year: "1000" }'),
])
def test_en_date_classifier_positive(classifier_fst, input_str, expected_output):
    output = pynini.shortestpath(input_str @ classifier_fst).string()
    assert output == expected_output

@pytest.mark.parametrize("invalid_str", [
    "abc",
    "",
    "123",    # Too short
    "12345",  # Too long
])
def test_en_date_classifier_negative(classifier_fst, invalid_str):
    with pytest.raises(pynini.FstOpError):
        output = (invalid_str @ classifier_fst)
        pynini.shortestpath(output).string()
