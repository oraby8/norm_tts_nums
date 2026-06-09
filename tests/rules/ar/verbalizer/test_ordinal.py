import pytest
import pynini
from pynumber_ar.rules.ar.verbalizer.ordinal import OrdinalVerbalizerFst

@pytest.fixture(scope="module")
def ordinal_fst():
    return OrdinalVerbalizerFst().fst

@pytest.mark.parametrize("input_str, expected", [
    ('ordinal { integer: "1" }', "الأول"),
    ('ordinal { integer: "2" }', "الثاني"),
    ('ordinal { integer: "3" }', "الثالث"),
    ('ordinal { integer: "4" }', "الرابع"),
    ('ordinal { integer: "5" }', "الخامس"),
    ('ordinal { integer: "6" }', "السادس"),
    ('ordinal { integer: "7" }', "السابع"),
    ('ordinal { integer: "8" }', "الثامن"),
    ('ordinal { integer: "9" }', "التاسع"),
])
def test_ar_ordinal_verbalizer_positive(ordinal_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ ordinal_fst).string()
    assert output == expected

@pytest.mark.parametrize("input_str", [
    'ordinal { integer: "A" }',
    'decimal { integer: "5" }',
])
def test_ar_ordinal_verbalizer_negative(ordinal_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ ordinal_fst).string()
