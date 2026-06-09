"""Command-line TN (WeTextProcessing-style)."""

from __future__ import annotations

import argparse
import sys

from pynumber_ar.normalizer import ArabicNormalizer, EnglishNormalizer
from pynumber_ar.rules.registry import reload_rules


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verbalize numbers in text for TTS (pynumber-ar)",
    )
    parser.add_argument("--text", "-t", required=True, help="Input text")
    parser.add_argument("--lang", "-l", default="ar", choices=["ar", "en"])
    parser.add_argument("--dialect", "-d", default="egy", help="Arabic: egy, uae, sau")
    parser.add_argument(
        "--preset",
        "-p",
        default=None,
        choices=["financial"],
        help="financial: spacing prep for Gulf financial prose",
    )
    parser.add_argument(
        "--mode",
        "-m",
        default="auto",
        choices=["auto", "token", "fst"],
        help="auto: token for Arabic, fst for English",
    )
    parser.add_argument(
        "--rules-dir",
        default=None,
        help="Directory with specials.yaml, scale_phrases.yaml, etc.",
    )
    parser.add_argument(
        "--reload-rules",
        action="store_true",
        help="Reload YAML rules before normalizing",
    )
    args = parser.parse_args(argv)

    if args.reload_rules:
        reload_rules()

    if args.lang == "ar":
        tn = ArabicNormalizer(
            dialect=args.dialect,
            preset=args.preset,
            mode=args.mode,
            rules_dir=args.rules_dir,
        )
    else:
        tn = EnglishNormalizer(mode=args.mode, rules_dir=args.rules_dir)

    sys.stdout.write(tn.normalize(args.text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
