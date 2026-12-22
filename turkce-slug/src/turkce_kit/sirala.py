"""Türk alfabesine göre sıralama.

Python'un ``sorted()`` fonksiyonu Unicode kod sırasına göre sıralar; bu yüzden
"çay", "zil"den sonra gelir. Bu modül Türk alfabesi sırasını uygular:

    >>> sort_tr(["zil", "çay", "cam"])
    ['cam', 'çay', 'zil']
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Callable, TypeVar

from .harf import lower_tr

__all__ = ["sort_key", "sort_tr", "ALPHABET"]

T = TypeVar("T")

ALPHABET = "abcçdefgğhıijklmnoöprsştuüvyz"
# Türk alfabesinde olmayan q, w, x Latin alfabesindeki yerlerine yerleştirilir.
_ORDER_STR = "abcçdefgğhıijklmnoöpqrsştuüvwxyz"
_ORDER = {ch: i for i, ch in enumerate(_ORDER_STR)}
_CIRCUMFLEX = str.maketrans({"â": "a", "î": "i", "û": "u"})


def _char_weight(ch: str) -> int:
    if ch in _ORDER:
        return 1000 + _ORDER[ch]
    code = ord(ch)
    # ASCII boşluk, noktalama ve rakamlar harflerden önce; diğerleri sonra gelir.
    return code if code < 128 else 2000 + code


def sort_key(text: str) -> tuple[tuple[int, ...], str]:
    """``sorted(..., key=sort_key)`` ile kullanılabilecek sıralama anahtarı."""
    folded = lower_tr(text).translate(_CIRCUMFLEX)
    return tuple(_char_weight(ch) for ch in folded), text


def sort_tr(
    items: Iterable[T],
    key: Callable[[T], str] | None = None,
    reverse: bool = False,
) -> list[T]:
    """Öğeleri Türk alfabesine göre sıralar.

    Args:
        items: Sıralanacak öğeler.
        key: Öğeden sıralama metnini çıkaran fonksiyon (ör. ``lambda k: k.ad``).
        reverse: True ise tersten sıralar.
    """
    if key is None:
        return sorted(items, key=sort_key, reverse=reverse)  # type: ignore[arg-type]
    return sorted(items, key=lambda item: sort_key(key(item)), reverse=reverse)
