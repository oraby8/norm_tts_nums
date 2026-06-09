# tests/rules/en/classifier/test_ordinal.py
import pytest
import pynini
from pynumber_ar.rules.en.classifier.ordinal import OrdinalFst

@pytest.fixture
def ordinal_fst():
    classifier = OrdinalFst()
    return classifier.fst

@pytest.mark.parametrize("input_str, expected", [
    ("1st", 'ordinal { integer: "1" }'),
    ("2nd", 'ordinal { integer: "2" }'),
    ("3rd", 'ordinal { integer: "3" }'),
    ("4th", 'ordinal { integer: "4" }'),
    ("21st", 'ordinal { integer: "21" }'),
])
def test_en_ordinal_classifier(ordinal_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ ordinal_fst).string()
    assert output == expected
