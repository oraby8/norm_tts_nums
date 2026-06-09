"""Backward-compatible aliases defaulting to Egyptian (egy)."""
from pynumber_ar.rules.ar.cardinal_builder import build_digit_fst, build_numbers_fst

build_egyptian_numbers_fst = lambda: build_numbers_fst("egy")
build_egyptian_digit_fst = lambda: build_digit_fst("egy")
