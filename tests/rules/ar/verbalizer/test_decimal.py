import pynini
import pytest
from pynumber_ar.rules.ar.verbalizer.decimal import DecimalVerbalizerFst

@pytest.fixture(scope="module")
def verbalizer_fst():
    return DecimalVerbalizerFst().fst

@pytest.mark.parametrize(
    "input_str, expected",
    [
        ('decimal { integer_part: "3" fractional_part: "14" }', "تلاتة فاصلة واحد أربعة"),
        ('decimal { integer_part: "39" fractional_part: "7" }', "تسعة وتلاتين فاصلة سبعة"),
    ]
)
def test_ar_decimal_verbalizer_positive(verbalizer_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ verbalizer_fst).string()
    assert output == expected

@pytest.mark.parametrize(
    "input_str",
    [
        ('decimal { invalid: "3" }'),
    ]
)
def test_ar_decimal_verbalizer_negative(verbalizer_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ verbalizer_fst).string()
