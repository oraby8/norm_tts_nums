"""Normalization presets for common use cases."""

from __future__ import annotations

from pynumber_ar.preprocess import prep_for_tts

def apply_preset(text: str, preset: str | None, *, lang: str, dialect: str) -> tuple[str, str]:
    """
    Apply preset preprocessing.

    Returns (processed_text, dialect). Use ``dialect='uae'`` with ``preset='financial'``
    for Gulf financial prose.
    """
    if not preset:
        return text, dialect

    if preset == "financial":
        return prep_for_tts(text), dialect

    raise ValueError(
        f"Unknown preset {preset!r}. Supported presets: 'financial'."
    )
