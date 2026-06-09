import pynini
import pytest
from pynumber_ar.rules.ar.verbalizer.currency import CurrencyVerbalizerFst

@pytest.fixture(scope="module")
def verbalizer_fst():
    return CurrencyVerbalizerFst().fst

@pytest.mark.parametrize(
    "input_str, expected",
    [
        ('currency { integer_part: "5" currency: "$" }', "خمسة دولار"),
        ('currency { integer_part: "50" currency: "درهم" }', "خمسين درهم"),
        ('currency { integer_part: "5" fractional_part: "50" currency: "$" }', "خمسة فاصلة خمسين دولار"),
        ('currency { integer_part: "50" fractional_part: "75" currency: "درهم" }', "خمسين فاصلة خمسة وسبعين درهم"),
        ('currency { integer_part: "275000" currency: "درهم" }', "متين وخمسة وسبعين ألف درهم"),
        ('currency { integer_part: "48500" currency: "درهم" }', "تمانية وأربعين ألف وخمسمية درهم"),
    ]
)
def test_ar_currency_verbalizer_positive(verbalizer_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ verbalizer_fst).string()
    assert output == expected

@pytest.mark.parametrize(
    "input_str",
    [
        ('currency { invalid: "5" }'),
    ]
)
def test_ar_currency_verbalizer_negative(verbalizer_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ verbalizer_fst).string()
