"""Örnek: bir fatura özetini Türkçe kurallarına uygun biçimde yazdırır.

Çalıştırmak için:  python examples/fatura.py
"""

from decimal import Decimal

from turkce_kit import ekle, money_to_words, slugify, sort_tr, upper_tr

musteri = "Zeynep Işık"
sehir = "İzmir"
urunler = {
    "Şemsiye": Decimal("249.90"),
    "Çanta": Decimal("1250.00"),
    "Ayakkabı": Decimal("899.50"),
    "Bere": Decimal("120.00"),
}

toplam = sum(urunler.values())

print(upper_tr(f"Sayın {musteri}"))
print(f"Siparişiniz {ekle(sehir, 'de')} bulunan depomuzdan gönderildi.\n")

for ad in sort_tr(urunler):
    print(f"  {ad:<10} {urunler[ad]:>10} TL")

print(f"\n  {'TOPLAM':<10} {toplam:>10} TL")
print(f"  Yalnız: {money_to_words(toplam)}")
print(f"\nFatura dosyası: fatura-{slugify(musteri)}.pdf")
