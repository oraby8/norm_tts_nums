"""Normalizer configuration (WeTextProcessing-style options)."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class NormalizerConfig:
    """
    Options for :class:`~pynumber_ar.normalizer.Normalizer`.

    Mirrors configurable flags in
    `WeTextProcessing <https://github.com/wenet-e2e/WeTextProcessing>`_ normalizers.
    """

    lang: str = "ar"
    dialect: str = "egy"
    preset: str | None = None
    mode: str = "auto"  # auto | token | fst
    rules_dir: Path | None = None
    enable_preprocessor: bool = True

    def cache_key(self) -> tuple:
        return (
            self.lang,
            self.dialect,
            self.preset,
            self.mode,
            str(self.rules_dir.resolve()) if self.rules_dir else None,
        )

    @classmethod
    def financial_ar(cls, dialect: str = "uae") -> NormalizerConfig:
        """Gulf financial prose: token mode + spacing preprocessor."""
        return cls(lang="ar", dialect=dialect, preset="financial", mode="token")
