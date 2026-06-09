import pytest
import pynini
from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst

@pytest.mark.parametrize("input_str, expected", [
    ('cardinal { integer: "0" }', "صفر"),
    ('cardinal { integer: "1" }', "واحد"),
    ('cardinal { integer: "5" }', "خمسة"),
])
def test_ar_cardinal_verbalizer_positive(input_str, expected):
    verbalizer = CardinalVerbalizerFst()
    fst = verbalizer.fst
    output = pynini.shortestpath(input_str @ fst).string()
    assert output == expected

@pytest.mark.parametrize("input_str", [
    'cardinal { integer: "A" }',
    'decimal { integer: "5" }',
])
def test_ar_cardinal_verbalizer_negative(input_str):
    verbalizer = CardinalVerbalizerFst()
    fst = verbalizer.fst
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ fst).string()

@pytest.mark.parametrize("input_str, expected", [
    ('cardinal { integer: "10" }', "عشرة"),
    ('cardinal { integer: "12" }', "اتناشر"),
    ('cardinal { integer: "19" }', "تسعتاشر"),
    ('cardinal { integer: "25" }', "خمسة وعشرين"),
    ('cardinal { integer: "100" }', "مية"),
    ('cardinal { integer: "1000" }', "ألف"),
    ('cardinal { integer: "2005" }', "ألفين وخمسة"),
    ('cardinal { integer: "3000" }', "تلاتة آلاف"),
    ('cardinal { integer: "48500" }', "تمانية وأربعين ألف وخمسمية"),
    ('cardinal { integer: "275000" }', "متين وخمسة وسبعين ألف"),
])
def test_ar_cardinal_verbalizer_multidigit(input_str, expected):
    verbalizer = CardinalVerbalizerFst()
    fst = verbalizer.fst
    output = pynini.shortestpath(input_str @ fst).string()
    assert output == expected
