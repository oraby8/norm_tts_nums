"""Dynamic YAML rule loading."""

from pathlib import Path

import pytest

from pynumber_ar.rules.registry import get_cardinal_specials, load_rules, reload_rules


def test_load_packaged_rules():
    rules = load_rules()
    assert rules.rules_dir.is_dir()
    assert ("99", "تسعة وتسعين") in get_cardinal_specials("uae")


def test_custom_rules_dir(tmp_path):
    custom = tmp_path / "specials.yaml"
    custom.write_text(
        'shared:\n  - input: "42"\n    output: "أربعة وعشرين"\n',
        encoding="utf-8",
    )
    reload_rules()
    pairs = get_cardinal_specials("egy", rules_dir=str(tmp_path))
    assert ("42", "أربعة وعشرين") in pairs


def test_reload_rules_clears_cache():
    reload_rules()  # should not raise
    assert load_rules().cardinal_specials
