"""
Dynamic rule registry (WeTextProcessing-style).

Rules live under ``rules/data/*.yaml``. Reload at runtime with :func:`reload_rules`.
"""

from __future__ import annotations

import functools
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover - PyYAML optional at runtime
    yaml = None  # type: ignore

from pynumber_ar.dialects import SUPPORTED_DIALECTS, normalize_dialect

_DEFAULT_DATA_DIR = Path(__file__).resolve().parent / "data"


@dataclass(frozen=True)
class RulesBundle:
    """Loaded rule artifacts for one rules directory."""

    rules_dir: Path
    cardinal_specials: dict[str, list[tuple[str, str]]]
    scale_phrases: dict[str, dict[str, str]]
    decimal_fractions: dict[str, str]
    token_units_regex: str


def _require_yaml() -> None:
    if yaml is None:
        raise ImportError(
            "PyYAML is required to load rule files. Install with: pip install pyyaml"
        )


def _read_yaml(path: Path) -> Any:
    _require_yaml()
    if not path.is_file():
        return {}
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def _parse_specials(data: dict) -> dict[str, list[tuple[str, str]]]:
    out: dict[str, list[tuple[str, str]]] = {d: [] for d in SUPPORTED_DIALECTS}
    shared = data.get("shared") or []
    for entry in shared:
        pair = (str(entry["input"]), str(entry["output"]))
        for d in SUPPORTED_DIALECTS:
            out[d].append(pair)
    for dialect in SUPPORTED_DIALECTS:
        for entry in data.get(dialect) or []:
            out[dialect].append((str(entry["input"]), str(entry["output"])))
    return out


def _parse_scale_phrases(data: dict) -> dict[str, dict[str, str]]:
    out: dict[str, dict[str, str]] = {}
    for dialect in SUPPORTED_DIALECTS:
        block = data.get(dialect) or {}
        out[dialect] = {str(k): str(v) for k, v in block.items()}
    return out


def _parse_decimal_fractions(data: dict) -> dict[str, str]:
    shared = data.get("shared") or {}
    return {str(k): str(v) for k, v in shared.items()}


def _build_units_regex(units: list[str]) -> str:
    patterns: list[str] = []
    for u in units:
        if u == "طلب":
            patterns.append("طلب(?:ات)?")
        elif u == "قطعة":
            patterns.append("قطعة(?:ة)?")
        else:
            patterns.append(re.escape(u))
    return "|".join(sorted(patterns, key=len, reverse=True))


def load_rules(rules_dir: Path | None = None) -> RulesBundle:
    """Load all YAML rules from *rules_dir* (default: packaged ``rules/data``)."""
    base = Path(rules_dir) if rules_dir else _DEFAULT_DATA_DIR
    specials = _parse_specials(_read_yaml(base / "specials.yaml"))
    scales = _parse_scale_phrases(_read_yaml(base / "scale_phrases.yaml"))
    decimals = _parse_decimal_fractions(_read_yaml(base / "decimal_fractions.yaml"))
    units_data = _read_yaml(base / "token_units.yaml")
    units = list(units_data.get("units") or [])
    if not units:
        units = ["%", "درهم", "ريال"]
    return RulesBundle(
        rules_dir=base,
        cardinal_specials=specials,
        scale_phrases=scales,
        decimal_fractions=decimals,
        token_units_regex=_build_units_regex(units),
    )


@functools.lru_cache(maxsize=8)
def get_rules(rules_dir: str | None = None) -> RulesBundle:
    path = Path(rules_dir).resolve() if rules_dir else None
    return load_rules(path)


def reload_rules() -> None:
    """Clear cached rules and normalizers after editing YAML rule files."""
    get_rules.cache_clear()
    from pynumber_ar.engine import clear_normalizer_cache
    from pynumber_ar.token_pipeline import clear_token_pipeline_cache

    clear_normalizer_cache()
    clear_token_pipeline_cache()


def get_cardinal_specials(dialect: str, rules_dir: str | None = None) -> list[tuple[str, str]]:
    d = normalize_dialect(dialect)
    return list(get_rules(rules_dir).cardinal_specials.get(d, []))


def get_scale_phrases(dialect: str, rules_dir: str | None = None) -> dict[str, str]:
    d = normalize_dialect(dialect)
    return dict(get_rules(rules_dir).scale_phrases.get(d, {}))


def get_decimal_fractions(rules_dir: str | None = None) -> dict[str, str]:
    return dict(get_rules(rules_dir).decimal_fractions)


def get_token_units_regex(rules_dir: str | None = None) -> str:
    return get_rules(rules_dir).token_units_regex
