import re

import pytest

from pynumber_ar import normalize, prep_for_tts
from pynumber_ar.engine import TextNormalizer
from pynumber_ar.token_pipeline import normalize_span


FINANCIAL_SNIPPET = (
    "برأس مال حوالي 275000 درهم، ومن أول شهر دخل علينا تقريباً 48500 درهم، "
    "والإيجار 18000 درهم، والرواتب 62000 درهم."
)


def test_prep_for_tts_spacing():
    assert prep_for_tts("3.2مليون") == "3.2 مليون"
    assert prep_for_tts("1 درهمنصرفه").startswith("1 درهم ")


def test_normalize_span_currency():
    n = TextNormalizer(lang="ar", dialect="uae")
    assert normalize_span(n, "100000 درهم") == "مية ألف درهم"
    assert normalize_span(n, "202500 درهم") == "ميتين ألف وخمسمية درهم"


def test_token_pipeline_snippet_no_mass_rollback():
    out = normalize(FINANCIAL_SNIPPET, lang="ar", dialect="uae")
    assert "275000" not in out
    assert "100000" not in out or "مية ألف" in out
    assert "cardinal {" not in out
    assert "currency {" not in out


def test_financial_preset_gulf():
    out = normalize(
        "دفعنا 1 درهمنصرفه و 3.2مليون درهم",
        lang="ar",
        dialect="uae",
        preset="financial",
    )
    assert "درهمنصرفه" not in out
    assert "3.2مليون" not in out


@pytest.mark.parametrize(
    "source,fragment",
    [
        ("100000 درهم", "مية ألف"),
        ("200000 درهم", "ميتين ألف"),
        ("32%", "بالمية"),
        ("6:45", "إلا ربع"),
    ],
)
def test_token_pipeline_individual_uae(source, fragment):
    assert fragment in normalize(source, lang="ar", dialect="uae")


def test_phone_number_with_context():
    text = "شكرًا! رقم هاتفك المحمول 31232156 سأحفظه الآن."
    out = normalize(text, lang="ar", dialect="uae", preset="financial")
    assert "31232156" not in out
    assert "ثلاثة واحد اثنين" in out


def test_phone_number_hyphen_grouped():
    text = "شكرًا! رقم هاتفك المحمول 312-32-156 سأحفظه الآن."
    out = normalize(text, lang="ar", dialect="uae", preset="financial")
    assert "312" not in out
    assert "32-156" not in out
    assert "ثلاثة واحد اثنين" in out


def test_eight_digit_cardinal_not_digitized():
    assert normalize("10000000", lang="ar", dialect="uae") == "عشرة مليون"


def test_financial_paragraph_mostly_verbalized():
    text = """عندنا مشروع برأس مال حوالي 275000 درهم، دخل علينا 48500 درهم،
    الإيجار 18000 درهم، الرواتب 62000 درهم، المبيعات 119300 درهم،
    ميزانية 45000 درهم، إيرادات 390000 درهم، كاش 350000 درهم."""
    out = normalize(text, lang="ar", dialect="uae", preset="financial")
    digits = re.findall(r"\d+", out)
    # allow at most a few stubborn literals; most numbers should be spoken
    assert len(digits) <= 3, f"too many literals left: {digits}"
    assert "275000" not in out
    assert "100000" not in out or "مية ألف" in out
