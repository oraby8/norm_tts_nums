import pynini
import pytest
from pynumber_ar.rules.ar.verbalizer.time import TimeVerbalizerFst

@pytest.fixture(scope="module")
def verbalizer_fst():
    return TimeVerbalizerFst().fst

@pytest.mark.parametrize(
    "input_str, expected",
    [
        ('time { hours: "8" minutes: "30" }', "تمانية ونص"),
        ('time { hours: "14" minutes: "45" }', "اتنين إلا ربع الضهر"),
    ]
)
def test_ar_time_verbalizer_positive(verbalizer_fst, input_str, expected):
    output = pynini.shortestpath(input_str @ verbalizer_fst).string()
    assert output == expected
