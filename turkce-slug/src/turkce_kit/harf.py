"""Türkçe kurallarına uygun büyük/küçük harf dönüşümleri.

Python'un yerleşik ``str.lower()`` ve ``str.upper()`` fonksiyonları Türkçedeki
I/ı ve İ/i harflerini yanlış dönüştürür:

    >>> "IŞIK".lower()
    'işik'
    >>> "istanbul".upper()
    'ISTANBUL'
"""

from __future__ import annotations

import re

__all__ = ["lower_tr", "upper_tr", "capitalize_tr", "title_tr", "equals_tr"]

_LOWER_MAP = str.maketrans({"I": "ı", "İ": "i"})
_UPPER_MAP = str.maketrans({"i": "İ", "ı": "I"})

# Kesme işaretinden sonra gelen ekler ("İstanbul'da") büyütülmez.
_WORD_START = re.compile(r"(?<![\w'’])\w")


def lower_tr(text: str) -> str:
    """Türkçe kurallarına göre küçük harfe çevirir (I -> ı, İ -> i)."""
    return text.translate(_LOWER_MAP).lower()


def upper_tr(text: str) -> str:
    """Türkçe kurallarına göre büyük harfe çevirir (i -> İ, ı -> I)."""
    return text.translate(_UPPER_MAP).upper()


def capitalize_tr(text: str) -> str:
    """İlk harfi büyük, gerisini küçük yapar: "iSTANBUL" -> "İstanbul"."""
    if not text:
        return text
    return upper_tr(text[0]) + lower_tr(text[1:])


def title_tr(text: str) -> str:
    """Her kelimenin ilk harfini büyütür: "ılık istanbul'da" -> "Ilık İstanbul'da"."""
    return _WORD_START.sub(lambda m: upper_tr(m.group()), lower_tr(text))


def equals_tr(a: str, b: str) -> bool:
    """İki metni Türkçe kurallarına göre büyük/küçük harf duyarsız karşılaştırır."""
    return lower_tr(a) == lower_tr(b)
