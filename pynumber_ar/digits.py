import re

ARABIC_INDIC_DIGITS = "٠١٢٣٤٥٦٧٨٩"
WESTERN_DIGITS = "0123456789"
_ARABIC_TO_WESTERN = str.maketrans(ARABIC_INDIC_DIGITS, WESTERN_DIGITS)
# 275,000 and 1,234,567 — not 5,50 (decimal comma)
_THOUSANDS_COMMA_RE = re.compile(r"(?<=\d),(?=(?:\d{3})+(?!\d))")


def to_western_digits(text: str) -> str:
    return text.translate(_ARABIC_TO_WESTERN)


def strip_thousands_commas(text: str) -> str:
    return _THOUSANDS_COMMA_RE.sub("", text)
