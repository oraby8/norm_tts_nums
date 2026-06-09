import pytest
import pynini
from pynumber_ar.rules.en.verbalizer.decimal import DecimalVerbalizerFst

@pytest.fixture(scope="module")
def decimal_fst():
    return DecimalVerbalizerFst().fst

@pytest.mark.parametrize("input_str, expected", [
    ('decimal { integer_part: "3" fractional_part: "14" }', "three point one four"),
    ('decimal { integer_part: "0" fractional_part: "5" }', "zero point five"),
    ('decimal { integer_part: "12" fractional_part: "34" }', "twelve point three four"),
])
def test_en_decimal_verbalizer_positive(decimal_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ decimal_fst).string()
    assert output == expected
    
@pytest.mark.parametrize("input_str", [
    ('decimal { integer_part: "A" fractional_part: "14" }'),
    ('cardinal { integer: "5" }'),
])
def test_en_decimal_verbalizer_negative(decimal_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ decimal_fst).string()
