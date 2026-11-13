def normalize_name(name: str) -> str:
    """Collapse runs of whitespace and capitalise each word."""
    return ' '.join(word.capitalize() for word in name.split())
