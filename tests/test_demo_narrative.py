"""Regression: long Gulf financial narrative must verbalize dates and clock times."""

import re

import pytest

from pynumber_ar.normalizer import ArabicNormalizer

_DATE_RE = re.compile(r"\d{4}/\d{2}/\d{2}")
_TIME_RE = re.compile(r"\d{1,2}:\d{2}")


@pytest.fixture(scope="module")
def normalizer():
    return ArabicNormalizer(dialect="uae", preset="financial")


@pytest.mark.parametrize(
    "snippet",
    [
        "بتاريخ 2026/03/14 الساعة 8:35 الصبح",
        "بتاريخ 2026/04/02 الساعة 11:20 بالليل",
        "يوم 2026/03/15 الساعة 9:42 الصبح",
        "بين الساعة 6:00 المغرب و11:30 بالليل",
        "بتاريخ 2026/06/11 الساعة 11:58 بالليل",
        "بتاريخ 2026/06/15 الساعة 6:20 المغرب",
    ],
)
def test_demo_snippets_have_no_literal_dates_or_times(normalizer, snippet):
    out = normalizer.normalize(snippet)
    assert not _DATE_RE.search(out), out
    assert not _TIME_RE.search(out), out
    assert " و الصبح" not in out
    assert " و المغرب" not in out


def test_demo_key_date_and_time_phrases(normalizer):
    assert "ألفين وستة وعشرين" in normalizer.normalize("2026/03/14")
    assert "ثمان" in normalizer.normalize("8:35")
    assert normalizer.normalize("9:00") == "تسعة"
    assert normalizer.normalize("6:00") == "ستة"
