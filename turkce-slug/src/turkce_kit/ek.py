"""Ünlü uyumu ve ünsüz benzeşmesine göre doğru eki ekleme.

Özellikle şablon metinlerde değişkenlere ek getirmek için kullanışlıdır:

    >>> ekle("Ankara", "de")
    "Ankara'da"
    >>> ekle("Zeynep", "e")
    "Zeynep'e"
    >>> ekle("2023", "de")
    "2023'te"

Sınırlamalar: Küçük harfli cins isimlerdeki ünsüz yumuşaması (kitap -> kitabı)
ve istisnalar (saat -> saate) uygulanmaz. Kısaltmaların okunuşu (TBMM'de) tahmin
edilmez. Asıl hedef özel isimler, sayılar ve ünsüz yumuşaması olmayan kelimelerdir.
"""

from __future__ import annotations

import re

from .harf import lower_tr

__all__ = ["ekle", "last_vowel", "two_way_vowel", "four_way_vowel", "SUFFIXES"]

VOWELS = "aeıioöuü"
_BACK = "aıou"
_ROUNDED = "oöuü"
_HARD = "fstkçşhp"  # "fıstıkçı şahap"
_CIRCUMFLEX = str.maketrans({"â": "a", "î": "i", "û": "u"})
_TRAILING_NUMBER = re.compile(r"(\d+)\W*$")

SUFFIXES = {
    "de": "bulunma hâli (-da/-de/-ta/-te)",
    "den": "ayrılma hâli (-dan/-den/-tan/-ten)",
    "e": "yönelme hâli (-a/-e/-ya/-ye)",
    "i": "belirtme hâli (-ı/-i/-u/-ü)",
    "in": "ilgi hâli (-ın/-in/-un/-ün)",
    "le": "vasıta (-la/-le/-yla/-yle)",
    "ler": "çoğul (-lar/-ler)",
}


def last_vowel(word: str) -> str:
    """Kelimenin son ünlüsünü döndürür (yoksa "e")."""
    for ch in reversed(lower_tr(word).translate(_CIRCUMFLEX)):
        if ch in VOWELS:
            return ch
    return "e"


def two_way_vowel(vowel: str) -> str:
    """Büyük ünlü uyumu: kalın ünlüden sonra "a", inceden sonra "e"."""
    return "a" if vowel in _BACK else "e"


def four_way_vowel(vowel: str) -> str:
    """Dörtlü uyum: ı, i, u, ü."""
    back, rounded = vowel in _BACK, vowel in _ROUNDED
    if back:
        return "u" if rounded else "ı"
    return "ü" if rounded else "i"


def _pronounced(word: str) -> str:
    """Ekin seçimi için kelimenin okunuşunu verir; sayıları yazıya çevirir."""
    match = _TRAILING_NUMBER.search(word)
    if match:
        from .sayi import number_to_words

        return number_to_words(int(match.group(1)))
    return lower_tr(word).translate(_CIRCUMFLEX)


def ekle(word: str, suffix: str, apostrophe: bool | None = None) -> str:
    """Kelimeye ünlü uyumuna uygun eki ekler.

    Args:
        word: Ek alacak kelime veya sayı.
        suffix: Ekin türü: "de", "den", "e", "i", "in", "le", "ler".
        apostrophe: Kesme işareti konulsun mu? Verilmezse özel isimlerde
            (büyük harfle başlayan) ve sayılarda otomatik konur.
    """
    if suffix not in SUFFIXES:
        raise ValueError(f"Bilinmeyen ek: {suffix!r}. Seçenekler: {', '.join(SUFFIXES)}")
    if not word:
        raise ValueError("Boş kelimeye ek eklenemez")

    sound = _pronounced(word)
    last = sound[-1]
    ends_vowel = last in VOWELS
    v = last_vowel(sound)
    a, i = two_way_vowel(v), four_way_vowel(v)
    d = "t" if last in _HARD else "d"
    y = "y" if ends_vowel else ""

    ending = {
        "de": f"{d}{a}",
        "den": f"{d}{a}n",
        "e": f"{y}{a}",
        "i": f"{y}{i}",
        "in": f"{'n' if ends_vowel else ''}{i}n",
        "le": f"{y}l{a}",
        "ler": f"l{a}r",
    }[suffix]

    if apostrophe is None:
        apostrophe = word[0].isupper() or word[-1].isdigit()
    return f"{word}'{ending}" if apostrophe else f"{word}{ending}"
