import pynini
import logging
import re

from pynumber_ar.dialects import normalize_dialect
from pynumber_ar.digits import strip_thousands_commas, to_western_digits
from pynumber_ar.presets import apply_preset
from pynumber_ar.token_pipeline import normalize_by_tokens

_LAM_FUSION_RE = re.compile(r"لـ\s+")

logger = logging.getLogger(__name__)

_INTERNAL_TAGS = (
    "cardinal {", "ordinal {", "decimal {", "measure {", "currency {",
    "time {", "date {", "digit_sequence {", "alphanumeric {",
)

_chars = pynini.Fst()
_s0 = _chars.add_state()
_s1 = _chars.add_state()
_chars.set_start(_s0)
_chars.set_final(_s1)
for i in range(1, 256):
    _chars.add_arc(_s0, pynini.Arc(i, i, pynini.Weight.one(_chars.weight_type()), _s1))
sigma_star = pynini.closure(_chars).optimize()

class TextNormalizer:
    def __init__(
        self,
        lang: str = "en",
        dialect: str = "egy",
        rules_dir: str | None = None,
    ):
        self.lang = lang
        self.dialect = normalize_dialect(dialect) if lang == "ar" else "egy"
        self.rules_dir = rules_dir
        self.classifier = None
        self.verbalizer = None
        self._load_fsts()
        
    def _load_fsts(self):
        if self.lang == "en":
            from pynumber_ar.rules.en.classifier.cardinal import CardinalFst as EnCardinalClassifier
            from pynumber_ar.rules.en.verbalizer.cardinal import CardinalVerbalizerFst as EnCardinalVerbalizer
            from pynumber_ar.rules.en.classifier.ordinal import OrdinalFst as EnOrdinalClassifier
            from pynumber_ar.rules.en.verbalizer.ordinal import OrdinalVerbalizerFst as EnOrdinalVerbalizer
            from pynumber_ar.rules.en.classifier.decimal import DecimalFst as EnDecimalClassifier
            from pynumber_ar.rules.en.verbalizer.decimal import DecimalVerbalizerFst as EnDecimalVerbalizer
            from pynumber_ar.rules.en.classifier.measure import MeasureFst as EnMeasureClassifier
            from pynumber_ar.rules.en.verbalizer.measure import MeasureVerbalizerFst as EnMeasureVerbalizer
            from pynumber_ar.rules.en.classifier.currency import CurrencyFst as EnCurrencyClassifier
            from pynumber_ar.rules.en.verbalizer.currency import CurrencyVerbalizerFst as EnCurrencyVerbalizer
            from pynumber_ar.rules.en.classifier.time import TimeFst as EnTimeClassifier
            from pynumber_ar.rules.en.verbalizer.time import TimeVerbalizerFst as EnTimeVerbalizer
            from pynumber_ar.rules.en.classifier.date import DateFst as EnDateClassifier
            from pynumber_ar.rules.en.verbalizer.date import DateVerbalizerFst as EnDateVerbalizer
            
            w = pynini.accep("", weight=0.1)
            
            class_fst = (
                (w + EnCardinalClassifier().fst) |
                (w + EnOrdinalClassifier().fst) |
                EnDecimalClassifier().fst |
                EnMeasureClassifier().fst |
                EnCurrencyClassifier().fst |
                EnTimeClassifier().fst |
                EnDateClassifier().fst
            )
            
            verb_fst = (
                EnCardinalVerbalizer().fst |
                EnOrdinalVerbalizer().fst |
                EnDecimalVerbalizer().fst |
                EnMeasureVerbalizer().fst |
                EnCurrencyVerbalizer().fst |
                EnTimeVerbalizer().fst |
                EnDateVerbalizer().fst
            )
            
            cd_class = pynini.cdrewrite(class_fst, "", "", sigma_star)
            cd_verb = pynini.cdrewrite(verb_fst, "", "", sigma_star)
            
            self.classifier = pynini.optimize(cd_class)
            self.verbalizer = pynini.optimize(cd_verb)
            
        elif self.lang == "ar":
            d = self.dialect
            rd = self.rules_dir
            from pynumber_ar.rules.ar.classifier.cardinal import CardinalFst as ArCardinalClassifier
            from pynumber_ar.rules.ar.verbalizer.cardinal import CardinalVerbalizerFst as ArCardinalVerbalizer
            from pynumber_ar.rules.ar.classifier.ordinal import OrdinalFst as ArOrdinalClassifier
            from pynumber_ar.rules.ar.verbalizer.ordinal import OrdinalVerbalizerFst as ArOrdinalVerbalizer
            from pynumber_ar.rules.ar.classifier.decimal import DecimalFst as ArDecimalClassifier
            from pynumber_ar.rules.ar.verbalizer.decimal import DecimalVerbalizerFst as ArDecimalVerbalizer
            from pynumber_ar.rules.ar.classifier.measure import MeasureFst as ArMeasureClassifier
            from pynumber_ar.rules.ar.verbalizer.measure import MeasureVerbalizerFst as ArMeasureVerbalizer
            from pynumber_ar.rules.ar.classifier.currency import CurrencyFst as ArCurrencyClassifier
            from pynumber_ar.rules.ar.verbalizer.currency import CurrencyVerbalizerFst as ArCurrencyVerbalizer
            from pynumber_ar.rules.ar.classifier.time import TimeFst as ArTimeClassifier
            from pynumber_ar.rules.ar.verbalizer.time import TimeVerbalizerFst as ArTimeVerbalizer
            from pynumber_ar.rules.ar.classifier.date import DateFst as ArDateClassifier
            from pynumber_ar.rules.ar.verbalizer.date import DateVerbalizerFst as ArDateVerbalizer
            from pynumber_ar.rules.ar.classifier.digit_sequence import DigitSequenceFst as ArDigitSeqClassifier
            from pynumber_ar.rules.ar.verbalizer.digit_sequence import DigitSequenceVerbalizerFst as ArDigitSeqVerbalizer
            from pynumber_ar.rules.ar.classifier.alphanumeric import AlphanumericFst as ArAlphanumericClassifier
            from pynumber_ar.rules.ar.verbalizer.alphanumeric import AlphanumericVerbalizerFst as ArAlphanumericVerbalizer
            
            w = pynini.accep("", weight=0.1)
            prefer = pynini.accep("", weight=0.01)
            
            class_fst = (
                (prefer + ArDigitSeqClassifier().fst) |
                (prefer + ArAlphanumericClassifier().fst) |
                (prefer + ArCurrencyClassifier().fst) |
                (prefer + ArMeasureClassifier().fst) |
                (prefer + ArDateClassifier().fst) |
                (prefer + ArTimeClassifier().fst) |
                (prefer + ArDecimalClassifier().fst) |
                (w + ArCardinalClassifier().fst) |
                (w + ArOrdinalClassifier().fst)
            )
            verb_fst = (
                ArCardinalVerbalizer(dialect=d, rules_dir=rd).fst |
                ArOrdinalVerbalizer().fst |
                ArDecimalVerbalizer(dialect=d, rules_dir=rd).fst |
                ArMeasureVerbalizer(dialect=d, rules_dir=rd).fst |
                ArCurrencyVerbalizer(dialect=d, rules_dir=rd).fst |
                ArTimeVerbalizer(dialect=d, rules_dir=rd).fst |
                ArDateVerbalizer(dialect=d, rules_dir=rd).fst |
                ArDigitSeqVerbalizer(dialect=d, rules_dir=rd).fst |
                ArAlphanumericVerbalizer().fst
            )
            
            cd_class = pynini.cdrewrite(class_fst, "", "", sigma_star)
            cd_verb = pynini.cdrewrite(verb_fst, "", "", sigma_star)
            
            self.classifier = pynini.optimize(cd_class)
            self.verbalizer = pynini.optimize(cd_verb)

    def normalize_fst(self, text: str) -> str:
        """Whole-string FST normalization (legacy path)."""
        if not self.classifier or not self.verbalizer:
            return text

        text = strip_thousands_commas(to_western_digits(text))

        try:
            tagged = pynini.shortestpath(pynini.escape(text) @ self.classifier)
            result = pynini.shortestpath(tagged @ self.verbalizer).string()
            if any(tag in result for tag in _INTERNAL_TAGS) and not any(
                tag in text for tag in _INTERNAL_TAGS
            ):
                return text
            return _LAM_FUSION_RE.sub("ل", result)
        except pynini.FstOpError as e:
            logger.debug(
                f"Failed to normalize '{text}' lang={self.lang} dialect={self.dialect}: {e}"
            )
            return text

    def normalize(self, text: str, *, mode: str = "auto") -> str:
        if mode == "auto":
            mode = "token" if self.lang == "ar" else "fst"
        if mode == "token":
            return normalize_by_tokens(self, text)
        return self.normalize_fst(text)

_default_normalizers: dict[tuple[str, str, str | None], TextNormalizer] = {}


def clear_normalizer_cache() -> None:
    _default_normalizers.clear()


def normalize(
    text: str,
    lang: str = "en",
    dialect: str = "egy",
    *,
    preset: str | None = None,
    mode: str = "auto",
    rules_dir: str | None = None,
) -> str:
    """
    Normalize text for TTS.

    Arabic uses token-by-token normalization by default (``mode='token'``).
    Use ``preset='financial'`` for Gulf financial prose (spacing prep + ``uae`` dialect).
  """
    text, dialect = apply_preset(text, preset, lang=lang, dialect=dialect)
    d = normalize_dialect(dialect) if lang == "ar" else "egy"
    key = (lang, d, rules_dir)
    if key not in _default_normalizers:
        _default_normalizers[key] = TextNormalizer(lang=lang, dialect=d, rules_dir=rules_dir)
    return _default_normalizers[key].normalize(text, mode=mode)
