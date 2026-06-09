"""
High-level normalizer API (WeTextProcessing-style).

Usage::

    from pynumber_ar.normalizer import ArabicNormalizer, EnglishNormalizer

    tn = ArabicNormalizer(dialect="uae", preset="financial")
    print(tn.normalize("كسبنا 275000 درهم"))
"""

from __future__ import annotations

from pathlib import Path

from pynumber_ar.config import NormalizerConfig
from pynumber_ar.engine import TextNormalizer
from pynumber_ar.presets import apply_preset
from pynumber_ar.rules.registry import reload_rules


class Normalizer:
    """Configurable text normalizer with tagger + verbalizer FSTs."""

    def __init__(
        self,
        config: NormalizerConfig | None = None,
        *,
        lang: str = "ar",
        dialect: str = "egy",
        preset: str | None = None,
        mode: str = "auto",
        rules_dir: str | Path | None = None,
        enable_preprocessor: bool = True,
    ):
        if config is None:
            config = NormalizerConfig(
                lang=lang,
                dialect=dialect,
                preset=preset,
                mode=mode,
                rules_dir=Path(rules_dir) if rules_dir else None,
                enable_preprocessor=enable_preprocessor,
            )
        self.config = config
        rules_path = str(config.rules_dir) if config.rules_dir else None
        self._engine = TextNormalizer(
            lang=config.lang,
            dialect=config.dialect,
            rules_dir=rules_path,
        )

    @property
    def lang(self) -> str:
        return self.config.lang

    @property
    def dialect(self) -> str:
        return self._engine.dialect

    def normalize(self, text: str) -> str:
        text, _dialect = apply_preset(
            text,
            self.config.preset,
            lang=self.config.lang,
            dialect=self.config.dialect,
        )
        return self._engine.normalize(text, mode=self.config.mode)

    def reload_rules(self) -> None:
        """Reload YAML rules and rebuild cached FSTs."""
        reload_rules()


class ArabicNormalizer(Normalizer):
    """Arabic TN with dialect and optional financial preset."""

    def __init__(
        self,
        dialect: str = "egy",
        preset: str | None = None,
        mode: str = "auto",
        rules_dir: str | Path | None = None,
    ):
        super().__init__(
            NormalizerConfig(
                lang="ar",
                dialect=dialect,
                preset=preset,
                mode=mode,
                rules_dir=Path(rules_dir) if rules_dir else None,
            )
        )


class EnglishNormalizer(Normalizer):
    """English TN (whole-string FST by default)."""

    def __init__(self, mode: str = "fst", rules_dir: str | Path | None = None):
        super().__init__(
            NormalizerConfig(
                lang="en",
                dialect="egy",
                mode=mode,
                rules_dir=Path(rules_dir) if rules_dir else None,
            )
        )
