"""Sayıları Türkçe yazıya çevirme (fatura, çek, senet için)."""

from __future__ import annotations

from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

__all__ = ["number_to_words", "money_to_words", "ordinal_tr"]

_ONES = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
_TENS = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]
_SCALES = ["", "bin", "milyon", "milyar", "trilyon", "katrilyon", "kentilyon"]


def _three_digits(n: int) -> list[str]:
    hundreds, rest = divmod(n, 100)
    tens, ones = divmod(rest, 10)
    words = []
    if hundreds:
        if hundreds > 1:
            words.append(_ONES[hundreds])
        words.append("yüz")  # "bir yüz" değil, "yüz"
    if tens:
        words.append(_TENS[tens])
    if ones:
        words.append(_ONES[ones])
    return words


def number_to_words(n: int, joined: bool = False) -> str:
    """Tam sayıyı Türkçe yazıya çevirir.

    Args:
        n: Çevrilecek tam sayı (negatif olabilir).
        joined: True ise kelimeler bitişik yazılır (çek/senet usulü).

    >>> number_to_words(1984)
    'bin dokuz yüz seksen dört'
    >>> number_to_words(1984, joined=True)
    'bindokuzyüzseksendört'
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("number_to_words yalnızca tam sayı (int) kabul eder")
    if n == 0:
        return "sıfır"

    words: list[str] = []
    if n < 0:
        words.append("eksi")
        n = -n

    groups = []
    while n:
        n, group = divmod(n, 1000)
        groups.append(group)
    if len(groups) > len(_SCALES):
        raise ValueError("Sayı desteklenen aralığın dışında")

    for i in range(len(groups) - 1, -1, -1):
        group = groups[i]
        if not group:
            continue
        if i == 1 and group == 1:
            words.append("bin")  # "bir bin" değil, "bin"
            continue
        words.extend(_three_digits(group))
        if _SCALES[i]:
            words.append(_SCALES[i])

    return ("" if joined else " ").join(words)


def _parse_amount(amount: int | float | str | Decimal) -> Decimal:
    if isinstance(amount, str):
        text = amount.strip().replace(" ", "")
        if "," in text:  # Türkçe biçim: 1.234,56
            text = text.replace(".", "").replace(",", ".")
        amount = text
    try:
        return Decimal(str(amount))
    except InvalidOperation:
        raise ValueError(f"Geçersiz tutar: {amount!r}") from None


def money_to_words(
    amount: int | float | str | Decimal,
    unit: str = "lira",
    subunit: str = "kuruş",
    joined: bool = False,
) -> str:
    """Para tutarını Türkçe yazıya çevirir.

    "1.234,56" gibi Türkçe biçimli metinleri de kabul eder.

    >>> money_to_words("1.234,50")
    'bin iki yüz otuz dört lira elli kuruş'
    """
    value = _parse_amount(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    negative = value < 0
    value = abs(value)
    whole = int(value)
    fraction = int((value - whole) * 100)

    parts = []
    if whole or not fraction:
        parts.append(f"{number_to_words(whole, joined)} {unit}")
    if fraction:
        parts.append(f"{number_to_words(fraction, joined)} {subunit}")

    text = " ".join(parts)
    return f"eksi {text}" if negative else text


def ordinal_tr(n: int) -> str:
    """Sıra sayısını yazıyla verir: 1 -> "birinci", 4 -> "dördüncü".

    >>> ordinal_tr(40)
    'kırkıncı'
    """
    from .ek import VOWELS, four_way_vowel, last_vowel

    word = number_to_words(n)
    if word.endswith("dört"):
        word = word[:-1] + "d"  # ünsüz yumuşaması: dört -> dördüncü
    v = four_way_vowel(last_vowel(word))
    if word[-1] in VOWELS:
        return f"{word}nc{v}"
    return f"{word}{v}nc{v}"
