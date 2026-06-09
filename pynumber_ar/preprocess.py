"""Text preprocessing before number normalization."""

from __future__ import annotations

import re

from pynumber_ar.digits import strip_thousands_commas, to_western_digits

# Insert space between digits and adjacent Arabic letters (3.2مليون → 3.2 مليون)
_DIGIT_TO_LETTER = re.compile(r"(\d)([ء-ي])")
_LETTER_TO_DIGIT = re.compile(r"([ء-ي])(\d)")

# Normalize common glued currency (درهمنصرفه → درهم نصرفه)
_CURRENCY_GLUE = re.compile(
    r"(درهم|ريال|جنيه|دولار|دينار)(?=[ء-ي])",
)

# Collapse repeated spaces
_WS = re.compile(r"[ \t]+")


def prep_for_tts(text: str) -> str:
    """Prepare Arabic/English running text for number verbalization."""
    text = to_western_digits(text)
    text = _DIGIT_TO_LETTER.sub(r"\1 \2", text)
    text = _LETTER_TO_DIGIT.sub(r"\1 \2", text)
    text = _CURRENCY_GLUE.sub(r"\1 ", text)
    return _WS.sub(" ", text)


def prep_span(span: str) -> str:
    """Prepare a single matched span (digits only, no letter spacing changes)."""
    return strip_thousands_commas(to_western_digits(span.strip()))
