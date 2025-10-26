from typing import Dict, Any
import hashlib


def sha256_of(value: str) -> str:
    """Return the SHA-256 hex digest for the provided string value."""
    return hashlib.sha256(value.encode('utf-8')).hexdigest()


def analyze_string(value: str) -> Dict[str, Any]:
    """Compute analysis properties for a given string.

    Returns a dictionary with:
      - length
      - is_palindrome (case-insensitive check)
      - unique_characters
      - word_count
      - sha256_hash
      - character_frequency_map
    """
    length = len(value)
    is_pal = value.lower() == value.lower()[::-1]
    unique_characters = len(set(value))
    word_count = len(value.split()) if value.strip() != '' else 0
    s_hash = sha256_of(value)

    freq: Dict[str, int] = {}
    for ch in value:
        freq[ch] = freq.get(ch, 0) + 1

    return {
        "length": length,
        "is_palindrome": is_pal,
        "unique_characters": unique_characters,
        "word_count": word_count,
        "sha256_hash": s_hash,
        "character_frequency_map": freq,
    }
