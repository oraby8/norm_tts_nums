# pynumber-ar

Convert written numbers in Arabic and English text into spoken forms suitable for **text-to-speech (TTS)**. Built with [Pynini](https://www.opengrm.org/twiki/bin/view/GRM/Pynini) weighted finite-state transducers (classify → verbalize).

## Features

- **Arabic** with dialect support: Egyptian (`egy`), UAE (`uae`), Saudi (`sau`)
- **English** cardinal, ordinal, decimal, currency, measure, time, and date
- **Token-by-token** Arabic normalization for long financial prose (partial success per number, no whole-paragraph rollback)
- Sentence-level normalization (numbers inside running text)
- Thousands separators (`275,000`), percentages, times (`8:15`, `6:45`), dates, phone/order IDs, and more
- **`preset="financial"`** — spacing cleanup for glued digits/words (Gulf TTS)

## Installation

From PyPI (when published):

```bash
pip install pynumber-ar
```

From source:

```bash
git clone <repository-url>
cd pynumber_ar
pip install -e .
```

With development dependencies:

```bash
pip install -e ".[dev]"
```

**Requirements:** Python 3.10+ and `pynini` (OpenGrm), plus `pyyaml` for rule files.

## Design (inspired by [WeTextProcessing](https://github.com/wenet-e2e/WeTextProcessing))

This library follows the same **tagger → verbalizer** pipeline as [WeTextProcessing](https://github.com/wenet-e2e/WeTextProcessing) / NeMo TN:

| WeTextProcessing | pynumber-ar |
|------------------|-------------|
| `Normalizer` / `InverseNormalizer` | `ArabicNormalizer` / `EnglishNormalizer` |
| `tn/chinese/rules/*.py` | `pynumber_ar/rules/data/*.yaml` (editable without code changes) |
| `overwrite_cache` / rebuild FSTs | `reload_rules()` after editing YAML |
| `wetn` CLI | `pynumber-ar-normalize` CLI |

**Extend rules dynamically** — add a line to `pynumber_ar/rules/data/specials.yaml`, then:

```python
from pynumber_ar import reload_rules
reload_rules()
```

Or pass a custom rules directory:

```python
from pynumber_ar import ArabicNormalizer

tn = ArabicNormalizer(dialect="uae", rules_dir="/path/to/my/rules")
tn.normalize("510000 درهم")
```

## Command line

```bash
pynumber-ar-normalize --text "كسبنا 275000 درهم" --lang ar --dialect uae --preset financial
```

## Quick start

```python
from pynumber_ar import normalize
from pynumber_ar.normalizer import ArabicNormalizer

# WeTextProcessing-style class API
tn = ArabicNormalizer(dialect="uae", preset="financial")
tn.normalize("كسبنا 275000 درهم")

# English
normalize("I have 5 apples", lang="en")
# → "I have five apples"

# Arabic (default dialect: Egyptian)
normalize("عندي 15 دقيقة", lang="ar")
# → "عندي خمستاشر دقيقة"

# Gulf dialects
normalize("عندي 15 دقيقة", lang="ar", dialect="uae")
# → "عندي خمسطعش دقيقة"

normalize("نسبة النجاح 99%", lang="ar", dialect="sau")
# → "نسبة النجاح تسعة وتسعين بالمية"

# Long Gulf financial text (token pipeline + spacing prep)
normalize(long_paragraph, lang="ar", dialect="uae", preset="financial")
```

## Financial / long Arabic text

Arabic uses a **token pipeline** by default: each number (with optional unit) is verbalized on its own, so one failure does not revert the whole paragraph.

```python
from pynumber_ar import normalize

text = "برأس مال 275000 درهم ودخل 48500 درهم و3.2مليون إيرادات"
normalize(text, lang="ar", dialect="uae", preset="financial")
```

- `preset="financial"` — inserts spaces (`3.2مليون` → `3.2 مليون`, `درهمنصرفه` → `درهم …`)
- Always set **`dialect="uae"`** or **`"sau"`** for Gulf copy

Force the legacy whole-string FST (English default, or Arabic explicitly):

```python
normalize(text, lang="ar", dialect="egy", mode="fst")
```

## Dialects

| Code | Region | Aliases |
|------|--------|---------|
| `egy` | Egyptian | `eg`, `egypt`, `egyptian` |
| `uae` | UAE / Gulf | `ae`, `emirates`, `gulf` |
| `sau` | Saudi | `sa`, `ksa`, `saudi` |

```python
from pynumber_ar import SUPPORTED_DIALECTS, normalize_dialect

normalize_dialect("ksa")   # → "sau"
# SUPPORTED_DIALECTS → frozenset({"egy", "uae", "sau"})
```

## API

### `normalize(text, lang="en", dialect="egy", *, preset=None, mode="auto")`

Normalize all numbers in `text` for the given language and dialect.

- **`lang`**: `"en"` or `"ar"`
- **`dialect`**: `"egy"`, `"uae"`, or `"sau"` (Arabic only; ignored for English)
- **`preset`**: `None` or `"financial"` (spacing prep for Arabic financial prose)
- **`mode`**: `"auto"` (Arabic → token, English → FST), `"token"`, or `"fst"`

Arabic token mode leaves individual spans unchanged if they cannot be verbalized; English FST mode may return the full input on failure.

### `TextNormalizer(lang="en", dialect="egy")`

Reusable normalizer instance (FSTs are built once and cached per `(lang, dialect)`).

```python
from pynumber_ar import TextNormalizer

normalizer = TextNormalizer(lang="ar", dialect="egy")
normalizer.normalize("كسبنا 48,500 درهم")
# → "كسبنا تمانية وأربعين ألف وخمسمية درهم"
```

## Supported patterns (Arabic)

| Type | Example input | Egyptian output (sample) |
|------|---------------|---------------------------|
| Cardinal | `103 طلب` | `مية وتلاتة طلب` |
| Currency | `1,250 جنيه` | `ألف ومتين وخمسين جنيه` |
| Percent | `99%` | `تسعة وتسعين في المية` |
| Time | `8:15` | `تمانية وربع` |
| Measure | `2.5 طن` | `اتنين ونص طن` |
| Decimal | `39.5 درجة` | `تسعة وتلاتين فاصلة خمسة درجة` |
| Date / year | `2026` | `ألفين وستة وعشرين` |
| Leading zeros | `0045` | `صفر صفر خمسة وأربعين` |

Gulf dialects use different spoken forms for the same digits (e.g. `خمسطعش` vs `خمستاشر`, `بالمية` vs `في المية`).

## Development

```bash
pip install -e ".[dev]"
pytest
```

Demo script:

```bash
python demo.py
```

## Project layout

```
pynumber_ar/
├── normalizer.py      # ArabicNormalizer / EnglishNormalizer (main API)
├── config.py          # NormalizerConfig options
├── engine.py          # FST tagger + verbalizer
├── token_pipeline.py  # Per-token normalization (Arabic default)
├── preprocess.py      # Financial text spacing
├── cli.py             # pynumber-ar-normalize
└── rules/
    ├── data/          # YAML rules (specials, units, scale phrases)
    ├── registry.py    # Dynamic rule loader
    ├── ar/            # Arabic FST classifiers & verbalizers
    └── en/            # English FST classifiers & verbalizers
tests/
```

## License

MIT
