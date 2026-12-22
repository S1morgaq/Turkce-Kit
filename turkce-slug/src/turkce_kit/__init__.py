"""turkce-kit: Türkçe metin işleme için bağımlılıksız araç seti.

>>> from turkce_kit import slugify, upper_tr, sort_tr, money_to_words, ekle
>>> slugify("İstanbul'da Güzel Bir Gün!")
'istanbulda-guzel-bir-gun'
>>> upper_tr("istanbul")
'İSTANBUL'
>>> sort_tr(["zil", "çay", "cam"])
['cam', 'çay', 'zil']
>>> money_to_words("1.250,75")
'bin iki yüz elli lira yetmiş beş kuruş'
>>> ekle("İzmir", "de")
"İzmir'de"
"""

from .ek import SUFFIXES, ekle
from .harf import capitalize_tr, equals_tr, lower_tr, title_tr, upper_tr
from .sayi import money_to_words, number_to_words, ordinal_tr
from .sirala import ALPHABET, sort_key, sort_tr
from .slug import asciify, slugify

__version__ = "0.2.0"

__all__ = [
    "ALPHABET",
    "SUFFIXES",
    "asciify",
    "capitalize_tr",
    "ekle",
    "equals_tr",
    "lower_tr",
    "money_to_words",
    "number_to_words",
    "ordinal_tr",
    "slugify",
    "sort_key",
    "sort_tr",
    "title_tr",
    "upper_tr",
]
