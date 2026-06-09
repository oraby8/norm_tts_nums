from pynumber_ar.config import NormalizerConfig
from pynumber_ar.dialects import SUPPORTED_DIALECTS, normalize_dialect
from pynumber_ar.engine import TextNormalizer, clear_normalizer_cache, normalize
from pynumber_ar.normalizer import ArabicNormalizer, EnglishNormalizer, Normalizer
from pynumber_ar.preprocess import prep_for_tts
from pynumber_ar.rules.registry import get_rules, load_rules, reload_rules
from pynumber_ar.token_pipeline import normalize_by_tokens, normalize_span

__version__ = "0.3.0"

__all__ = [
    "ArabicNormalizer",
    "EnglishNormalizer",
    "Normalizer",
    "NormalizerConfig",
    "SUPPORTED_DIALECTS",
    "TextNormalizer",
    "clear_normalizer_cache",
    "get_rules",
    "load_rules",
    "normalize",
    "normalize_by_tokens",
    "normalize_dialect",
    "normalize_span",
    "prep_for_tts",
    "reload_rules",
    "__version__",
]
