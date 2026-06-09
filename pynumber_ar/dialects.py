"""Arabic dialect identifiers and aliases."""

SUPPORTED_DIALECTS = frozenset({"egy", "uae", "sau"})

_DIALECT_ALIASES = {
    "eg": "egy",
    "egypt": "egy",
    "egyptian": "egy",
    "ae": "uae",
    "uae": "uae",
    "emirates": "uae",
    "gulf": "uae",
    "sa": "sau",
    "sau": "sau",
    "ksa": "sau",
    "saudi": "sau",
}


def normalize_dialect(dialect: str | None, *, default: str = "egy") -> str:
    if dialect is None or dialect == "":
        return default
    key = dialect.strip().lower()
    resolved = _DIALECT_ALIASES.get(key, key)
    if resolved not in SUPPORTED_DIALECTS:
        raise ValueError(
            f"Unsupported dialect {dialect!r}. "
            f"Choose from: {', '.join(sorted(SUPPORTED_DIALECTS))}"
        )
    return resolved
