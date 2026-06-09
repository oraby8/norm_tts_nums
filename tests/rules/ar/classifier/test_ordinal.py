import pytest
import pynini
from pynumber_ar.rules.ar.classifier.ordinal import OrdinalFst

@pytest.fixture(scope="module")
def ordinal_fst():
    return OrdinalFst().fst

@pytest.mark.parametrize("input_str, expected_output", [
    ("الـ 1", 'ordinal { integer: "1" }'),
    ("الـ 2", 'ordinal { integer: "2" }'),
    ("الـ 3", 'ordinal { integer: "3" }'),
    ("الـ 4", 'ordinal { integer: "4" }'),
    ("الـ 5", 'ordinal { integer: "5" }'),
    ("الـ 6", 'ordinal { integer: "6" }'),
    ("الـ 7", 'ordinal { integer: "7" }'),
    ("الـ 8", 'ordinal { integer: "8" }'),
    ("الـ 9", 'ordinal { integer: "9" }'),
])
def test_ar_ordinal_classifier_positive(ordinal_fst, input_str, expected_output):
    output = pynini.shortestpath(input_str @ ordinal_fst).string()
    assert output == expected_output

@pytest.mark.parametrize("input_str", [
    "abc",
    "الـ 1a",
    " 1 ",
    "1",
])
def test_ar_ordinal_classifier_negative(ordinal_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ ordinal_fst).string()
