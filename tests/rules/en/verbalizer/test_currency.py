import pynini
import pytest
from pynumber_ar.rules.en.verbalizer.currency import CurrencyVerbalizerFst

@pytest.fixture(scope="module")
def verbalizer_fst():
    return CurrencyVerbalizerFst().fst

@pytest.mark.parametrize(
    "input_str, expected",
    [
        ('currency { integer_part: "5" currency: "$" }', "five dollars"),
        ('currency { integer_part: "5" fractional_part: "50" currency: "$" }', "five dollars and fifty cents"),
    ]
)
def test_en_currency_verbalizer_positive(verbalizer_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ verbalizer_fst).string()
    assert output == expected

@pytest.mark.parametrize(
    "input_str",
    [
        ('currency { invalid: "5" }'),
    ]
)
def test_en_currency_verbalizer_negative(verbalizer_fst, input_str):
    with pytest.raises(pynini.FstOpError):
        pynini.shortestpath(input_str @ verbalizer_fst).string()
