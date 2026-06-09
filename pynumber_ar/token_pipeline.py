"""Token-by-token normalization: find numeric spans and verbalize each independently."""

from __future__ import annotations

import functools
import logging
import re
from typing import TYPE_CHECKING

import pynini

from pynumber_ar.preprocess import prep_span
from pynumber_ar.rules.registry import get_scale_phrases, get_token_units_regex

if TYPE_CHECKING:
    from pynumber_ar.engine import TextNormalizer

logger = logging.getLogger(__name__)

_LAM_FUSION_RE = re.compile(r"لـ\s+")

_SLASH_DATE = re.compile(r"^(\d{4})/(\d{2})/(\d{2})$")

# Phone / ID context within ~40 chars before the digit run (WeTextProcessing-style context TN).
_PHONE_CTX = re.compile(
    r"(?:"
    r"هاتف|محمول|جوال|تليفون|موبايل|واتس(?:اب)?|"
    r"رقم(?:\s*(?:هاتف|جوال|محمول))?|"
    r"mobile|phone"
    r")",
    re.IGNORECASE,
)

_MIN_PHONE_CTX_LEN = 7
_MAX_PHONE_LEN = 15
_PHONE_FALLBACK_MIN_LEN = 8

_GROUPED_DIGITS = re.compile(r"^\d+(?:[-\s]\d+)+$")

_INTERNAL_TAGS = (
    "cardinal {",
    "ordinal {",
    "decimal {",
    "measure {",
    "currency {",
    "time {",
    "date {",
    "digit_sequence {",
    "alphanumeric {",
)


@functools.lru_cache(maxsize=8)
def _compile_span_regex(rules_dir: str | None) -> re.Pattern[str]:
    units = get_token_units_regex(rules_dir)
    return re.compile(
        rf"""
        (?P<span>
            \d{{4}}/\d{{2}}/\d{{2}}
            |
            [0-9A-Za-z]*[A-Za-z][0-9A-Za-z]*
            |
            الـ\s*[\d٠-٩]+
            |
            \d{{1,2}}:\d{{2}}
            |
            \d+(?:[-\s]\d+)+
            |
            \d{{1,3}}(?:,\d{{3}})+(?:\.\d+)?
            (?:\s*(?:{units}))?
            |
            \d+(?:\.\d+)?
            (?:\s*(?:{units}))?
        )
        """,
        re.VERBOSE,
    )


def clear_token_pipeline_cache() -> None:
    _compile_span_regex.cache_clear()


def _has_tag_leak(text: str) -> bool:
    return any(tag in text for tag in _INTERNAL_TAGS)


def _scale_phrase_override(span: str, dialect: str, rules_dir: str | None) -> str | None:
    return get_scale_phrases(dialect, rules_dir).get(span.strip())


def _collapse_grouped_digits(span: str) -> str | None:
    """312-32-156 → 31232156 when the span is a hyphen/space grouped digit run."""
    if not _GROUPED_DIGITS.match(span.strip()):
        return None
    digits = re.sub(r"[\s-]", "", span)
    return digits if _is_phone_length(digits) else None


def _is_phone_length(digits: str) -> bool:
    return digits.isdigit() and _MIN_PHONE_CTX_LEN <= len(digits) <= _MAX_PHONE_LEN


def _verbalize_phone_digits(normalizer: TextNormalizer, digits: str) -> str | None:
    if not _is_phone_length(digits):
        return None
    tag = f'digit_sequence {{ value: "{digits}" mode: "phone" }}'
    try:
        result = pynini.shortestpath(pynini.escape(tag) @ normalizer.verbalizer).string()
    except pynini.FstOpError:
        return None
    if _has_tag_leak(result):
        return None
    return _LAM_FUSION_RE.sub("ل", result)


def _verbalize_slash_date(normalizer: TextNormalizer, prepared: str) -> str | None:
    match = _SLASH_DATE.match(prepared)
    if not match:
        return None
    year, month, day = match.groups()
    tag = f'date {{ day: "{day}" month: "{month}" year: "{year}" }}'
    try:
        result = pynini.shortestpath(pynini.escape(tag) @ normalizer.verbalizer).string()
    except pynini.FstOpError:
        return None
    if _has_tag_leak(result):
        return None
    return _LAM_FUSION_RE.sub("ل", result)


def normalize_span(
    normalizer: TextNormalizer,
    span: str,
    *,
    left_context: str = "",
) -> str:
    """Verbalize a single numeric span; return original span on failure."""
    original = span
    prepared = prep_span(span)
    if not prepared:
        return original

    date_spoken = _verbalize_slash_date(normalizer, prepared)
    if date_spoken is not None:
        return date_spoken

    override = _scale_phrase_override(
        prepared, normalizer.dialect, normalizer.rules_dir
    )
    if override is not None:
        return override

    grouped_digits = _collapse_grouped_digits(original)
    if grouped_digits and (
        _PHONE_CTX.search(left_context)
        or len(grouped_digits) >= _PHONE_FALLBACK_MIN_LEN
    ):
        phone = _verbalize_phone_digits(normalizer, grouped_digits)
        if phone is not None:
            return phone

    if _PHONE_CTX.search(left_context):
        phone = _verbalize_phone_digits(normalizer, prepared)
        if phone is not None:
            return phone

    try:
        tagged = pynini.shortestpath(pynini.escape(prepared) @ normalizer.classifier)
        result = pynini.shortestpath(tagged @ normalizer.verbalizer).string()
        if _has_tag_leak(result):
            if len(prepared) >= _PHONE_FALLBACK_MIN_LEN and prepared.isdigit():
                phone = _verbalize_phone_digits(normalizer, prepared)
                if phone is not None:
                    return phone
            logger.debug("Tag leak for span %r -> keeping literal", span)
            return original
        return _LAM_FUSION_RE.sub("ل", result)
    except pynini.FstOpError as exc:
        logger.debug("FST failed for span %r: %s", span, exc)
        if len(prepared) >= _PHONE_FALLBACK_MIN_LEN and prepared.isdigit():
            phone = _verbalize_phone_digits(normalizer, prepared)
            if phone is not None:
                return phone
        return original


def normalize_by_tokens(normalizer: TextNormalizer, text: str) -> str:
    """Normalize each numeric span in isolation and splice results back."""
    span_re = _compile_span_regex(normalizer.rules_dir)
    matches = list(span_re.finditer(text))
    if not matches:
        return _LAM_FUSION_RE.sub("ل", text)

    out: list[str] = []
    cursor = 0
    for match in matches:
        out.append(text[cursor : match.start()])
        left_context = text[max(0, match.start() - 40) : match.start()]
        spoken = normalize_span(
            normalizer, match.group("span"), left_context=left_context
        )
        out.append(spoken)
        cursor = match.end()
    out.append(text[cursor:])
    return _LAM_FUSION_RE.sub("ل", "".join(out))
