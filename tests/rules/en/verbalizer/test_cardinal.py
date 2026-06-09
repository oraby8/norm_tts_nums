import pynini
import pytest
from pynumber_ar.rules.en.verbalizer.cardinal import CardinalVerbalizerFst

@pytest.fixture(scope="module")
def cardinal_fst():
    return CardinalVerbalizerFst().fst

@pytest.mark.parametrize(
    "input_str, expected",
    [
        ('cardinal { integer: "0" }', "zero"),
        ('cardinal { integer: "1" }', "one"),
        ('cardinal { integer: "5" }', "five"),
        ('cardinal { integer: "9" }', "nine"),
    ]
)
def test_en_cardinal_verbalizer_positive(cardinal_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ cardinal_fst).string()
    assert output == expected

@pytest.mark.parametrize(
    "input_str",
    [
        'cardinal { decimal: "5" }',  
    ]
)
def test_en_cardinal_verbalizer_negative(cardinal_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ cardinal_fst).string()

@pytest.mark.parametrize("input_str, expected", [
    ('cardinal { integer: "10" }', "ten"),
    ('cardinal { integer: "21" }', "twenty one"),
    ('cardinal { integer: "105" }', "one hundred five"),
    ('cardinal { integer: "999" }', "nine hundred ninety nine"),
])
def test_en_cardinal_verbalizer_multidigit(cardinal_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ cardinal_fst).string()
    assert output == expected

