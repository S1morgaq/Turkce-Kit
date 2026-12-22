"""URL dostu slug üretimi ve ASCII'ye çevirme."""

from __future__ import annotations

import re
import unicodedata

from .harf import lower_tr

__all__ = ["asciify", "slugify"]

_ASCII_MAP = str.maketrans(
    {
        "ç": "c",
        "Ç": "C",
        "ğ": "g",
        "Ğ": "G",
        "ı": "i",
        "İ": "I",
        "ö": "o",
        "Ö": "O",
        "ş": "s",
        "Ş": "S",
        "ü": "u",
        "Ü": "U",
        "â": "a",
        "Â": "A",
        "î": "i",
        "Î": "I",
        "û": "u",
        "Û": "U",
    }
)

_APOSTROPHES = re.compile(r"['’`´]")
_NON_ALNUM = re.compile(r"[^a-z0-9]+")


def asciify(text: str) -> str:
    """Türkçe karakterleri ASCII karşılıklarına çevirir, diğer aksanları siler.

    >>> asciify("Çağrı Şükrü")
    'Cagri Sukru'
    """
    text = text.translate(_ASCII_MAP)
    normalized = unicodedata.normalize("NFKD", text)
    return "".join(ch for ch in normalized if not unicodedata.combining(ch))


def slugify(text: str, separator: str = "-", max_length: int | None = None) -> str:
    """Metni URL dostu bir slug'a çevirir.

    Args:
        text: Dönüştürülecek metin.
        separator: Kelimeler arası ayraç (varsayılan "-").
        max_length: Verilirse slug bu uzunluğu aşmaz; kelime ortasından kesmez.

    >>> slugify("İstanbul'da Güzel Bir Gün!")
    'istanbulda-guzel-bir-gun'
    """
    text = _APOSTROPHES.sub("", text)
    text = asciify(lower_tr(text)).lower()
    slug = _NON_ALNUM.sub(separator, text).strip(separator)

    if max_length is not None and len(slug) > max_length:
        cut = slug[:max_length]
        if separator in cut and slug[max_length : max_length + len(separator)] != separator:
            cut = cut.rsplit(separator, 1)[0]
        slug = cut.strip(separator)

    return slug
