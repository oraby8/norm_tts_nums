"""Dialect normalization cases from tests/data/arabic_spoken_numbers_dialects.csv."""

import pytest
import json
from pynumber_ar.engine import normalize

# (dialect, written_text, spoken_text) — 10 cases × 3 dialects
DIALECT_CASES = [
    # Egyptian
    ("egy", "دفعت 3,750 جنيه", "دفعت تلات تلاف وسبعمية وخمسين جنيه"),
    ("egy", "المسافة 120 كم", "المسافة مية وعشرين كيلو"),
    ("egy", "عندنا 64 موظف", "عندنا أربعة وستين موظف"),
    ("egy", "الحرارة 39.5 درجة", "الحرارة تسعة وتلاتين فاصلة خمسة درجة"),
    ("egy", "الكود 2026", "الكود ألفين وستة وعشرين"),
    ("egy", "موعد الرحلة 6:45", "موعد الرحلة سبعة إلا ربع"),
    ("egy", "الطلبية فيها 700 قطعة", "الطلبية فيها سبعمية قطعة"),
    ("egy", "رقم الشقة 1402", "رقم الشقة ألف وربعمية واتنين"),
    ("egy", "وصلنا 999 رسالة", "وصلنا تسعمية تسعة وتسعين رسالة"),
    ("egy", "الوزن 0.75 كيلو", "الوزن صفر فاصلة خمسة وسبعين كيلو"),

    # UAE
    ("uae", "دفعت 3,750 درهم", "دفعت ثلاثة آلاف وسبعمية وخمسين درهم"),
    ("uae", "المسافة 120 كم", "المسافة مية وعشرين كيلو"),
    ("uae", "عندنا 64 موظف", "عندنا أربعة وستين موظف"),
    ("uae", "الحرارة 39.5 درجة", "الحرارة تسعة وثلاثين فاصلة خمسة درجة"),
    ("uae", "الكود 2026", "الكود ألفين وستة وعشرين"),
    ("uae", "موعد الرحلة 6:45", "موعد الرحلة سبع إلا ربع"),
    ("uae", "الطلبية فيها 700 قطعة", "الطلبية فيها سبعمية قطعة"),
    ("uae", "رقم الشقة 1402", "رقم الشقة ألف وربعمية واثنين"),
    ("uae", "وصلنا 999 رسالة", "وصلنا تسعمية وتسعة وتسعين رسالة"),
    ("uae", "الوزن 0.75 كيلو", "الوزن صفر فاصلة خمسة وسبعين كيلو"),

    # Saudi
    ("sau", "دفعت 3,750 ريال", "دفعت ثلاثة آلاف وسبعمية وخمسين ريال"),
    ("sau", "المسافة 120 كم", "المسافة مية وعشرين كيلو"),
    ("sau", "عندنا 64 موظف", "عندنا أربعة وستين موظف"),
    ("sau", "الحرارة 39.5 درجة", "الحرارة تسعة وثلاثين فاصلة خمسة درجة"),
    ("sau", "الكود 2026", "الكود ألفين وستة وعشرين"),
    ("sau", "موعد الرحلة 6:45", "موعد الرحلة سبع إلا ربع"),
    ("sau", "الطلبية فيها 700 قطعة", "الطلبية فيها سبعمية قطعة"),
    ("sau", "رقم الشقة 1402", "رقم الشقة ألف وربعمية واثنين"),
    ("sau", "وصلنا 999 رسالة", "وصلنا تسعمية وتسعة وتسعين رسالة"),
    ("sau", "الوزن 0.75 كيلو", "الوزن صفر فاصلة خمسة وسبعين كيلو"),
]

def log_failure(dialect, source, expected, output):
    with open("logs/test_dialect_csv_phase_2.json", "a", encoding="utf-8") as f:
        json.dump({"dialect": dialect, "source": source, "expected": expected, "output": output}, f, ensure_ascii=False)

@pytest.mark.parametrize("dialect,source,expected", DIALECT_CASES)
def test_dialect_normalization(dialect, source, expected):
    output = normalize(source, lang="ar", dialect=dialect)
    if output != expected:
        log_failure(dialect, source, expected, output)
    assert output == expected


def test_dialect_case_count():
    assert len(DIALECT_CASES) == 30
