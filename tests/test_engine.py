from pynumber_ar.engine import normalize

def test_engine_normalize_en():
    assert normalize("5", lang="en") == "five"

def test_engine_unsupported_language():
    # 'fr' is not implemented yet, so it should return the original text
    assert normalize("5", lang="fr") == "5"

def test_engine_normalize_ar():
    assert normalize("٥", lang="ar") == "خمسة"

def test_engine_fallback_on_failure():
    # If the text cannot be normalized by the verbalizer, it should return the original text.
    assert normalize("1000000", lang="en") == "1000000"

def test_engine_ordinal_en():
    from pynumber_ar.engine import normalize
    assert normalize("1st", lang="en") == "first"

def test_engine_sentence_level_en():
    from pynumber_ar.engine import normalize
    assert normalize("I have 5 apples", lang="en") == "I have five apples"
    assert normalize("She placed 1st in the race", lang="en") == "She placed first in the race"

def test_engine_sentence_level_ar():
    from pynumber_ar.engine import normalize
    assert normalize("عندي 5 تفاحات", lang="ar") == "عندي خمسة تفاحات"

def test_engine_decimal_en():
    from pynumber_ar.engine import normalize
    assert normalize("Pi is 3.14", lang="en") == "Pi is three point one four"

def test_engine_ordinal_ar():
    from pynumber_ar.engine import normalize
    assert normalize("الـ ١", lang="ar") == "الأول"
    assert normalize("فاز بالمركز الـ ١", lang="ar") == "فاز بالمركز الأول"

def test_engine_decimal_ar():
    from pynumber_ar.engine import normalize
    assert normalize("٣.١٤", lang="ar") == "تلاتة فاصلة واحد أربعة"
    assert normalize("النسبة هي ٣.١٤", lang="ar") == "النسبة هي تلاتة فاصلة واحد أربعة"

def test_engine_measure_en():
    from pynumber_ar.engine import normalize
    assert normalize("50%", lang="en") == "fifty percent"

def test_engine_measure_ar():
    from pynumber_ar.engine import normalize
    assert normalize("٥٠%", lang="ar") == "خمسين في المية"

def test_engine_currency_en():
    from pynumber_ar.engine import normalize
    assert normalize("$5", lang="en") == "five dollars"

def test_engine_currency_ar():
    from pynumber_ar.engine import normalize
    assert normalize("٥$", lang="ar") == "خمسة دولار"

def test_engine_time_en():
    from pynumber_ar.engine import normalize
    assert normalize("10:30", lang="en") == "ten thirty"

def test_engine_time_ar():
    from pynumber_ar.engine import normalize
    assert normalize("١٠:٣٠", lang="ar") == "عشرة ونص"

def test_engine_date_en():
    from pynumber_ar.engine import normalize
    assert normalize("2023", lang="en") == "twenty twenty three"

def test_engine_date_ar():
    from pynumber_ar.engine import normalize
    assert normalize("٢٠٢٣", lang="ar") == "ألفين وتلاتة وعشرين"

def test_engine_sentence_currency_thousands_ar():
    text = "برأس مال حوالي 275,000 درهم، ومن أول شهر دخل علينا تقريباً 48,500 درهم"
    expected = (
        "برأس مال حوالي متين وخمسة وسبعين ألف درهم، "
        "ومن أول شهر دخل علينا تقريباً تمانية وأربعين ألف وخمسمية درهم"
    )
    assert normalize(text, lang="ar") == expected


def test_engine_dialect_uae():
    assert normalize("عندي 15 دقيقة", lang="ar", dialect="uae") == "عندي خمسطعش دقيقة"
    assert normalize("نسبة الإنجاز 99%", lang="ar", dialect="uae") == (
        "نسبة الإنجاز تسعة وتسعين بالمية"
    )


def test_engine_dialect_aliases():
    assert normalize("عندي 15 دقيقة", lang="ar", dialect="egyptian") == "عندي خمستاشر دقيقة"
    assert normalize("عندي 15 دقيقة", lang="ar", dialect="ksa") == "عندي خمسطعش دقيقة"

