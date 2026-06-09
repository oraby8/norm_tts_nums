import pynini
import pytest
from pynumber_ar.rules.en.classifier.time import TimeFst

@pytest.fixture(scope="module")
def classifier_fst():
    classifier = TimeFst()
    return classifier.fst

@pytest.mark.parametrize("input_str,expected_output", [
    ("10:30", 'time { hours: "10" minutes: "30" }'),
    ("01:05", 'time { hours: "01" minutes: "05" }'),
    ("12:00", 'time { hours: "12" minutes: "00" }'),
    ("23:59", 'time { hours: "23" minutes: "59" }'),
])
def test_en_time_classifier_positive(classifier_fst, input_str, expected_output):
    output = pynini.shortestpath(input_str @ classifier_fst).string()
    assert output == expected_output

@pytest.mark.parametrize("invalid_str", [
    "10:60",
    "24:00",
    "25:30",
    "1:5",
    "abc",
    "10:30am",
])
def test_en_time_classifier_negative(classifier_fst, invalid_str):
    with pytest.raises(pynini.FstOpError):
        output = (invalid_str @ classifier_fst)
        pynini.shortestpath(output).string()
