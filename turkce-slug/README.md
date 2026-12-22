# turkce-kit

[![CI](https://github.com/KULLANICI_ADINIZ/turkce-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/KULLANICI_ADINIZ/turkce-kit/actions/workflows/ci.yml)
[![Lisans: MIT](https://img.shields.io/badge/lisans-MIT-blue.svg)](LICENSE)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)

Türkçe metinlerle çalışırken yerleşik Python fonksiyonlarının yanlış yaptığı işleri doğru yapan,
**hiçbir bağımlılığı olmayan** küçük bir araç seti.

```python
>>> "IŞIK".lower()                  # Python'un yerleşik fonksiyonu
'işik'                              # ❌ yanlış
>>> sorted(["zil", "çay", "cam"])
['cam', 'zil', 'çay']               # ❌ yanlış
```

```python
>>> from turkce_kit import lower_tr, sort_tr
>>> lower_tr("IŞIK")
'ışık'                              # ✅
>>> sort_tr(["zil", "çay", "cam"])
['cam', 'çay', 'zil']               # ✅
```

## Özellikler

| Modül | Ne yapar | Örnek |
|---|---|---|
| **harf** | Türkçe büyük/küçük harf | `upper_tr("istanbul")` → `İSTANBUL` |
| **slug** | URL dostu slug | `slugify("İstanbul'da Bir Gün")` → `istanbulda-bir-gun` |
| **sirala** | Türk alfabesine göre sıralama | `sort_tr(["şeker", "su"])` → `["su", "şeker"]` |
| **sayi** | Sayıyı ve parayı yazıya çevirme | `money_to_words("1.234,50")` → `bin iki yüz otuz dört lira elli kuruş` |
| **ek** | Ünlü uyumuna göre ek getirme | `ekle("2023", "de")` → `2023'te` |

## Kurulum

```bash
pip install git+https://github.com/KULLANICI_ADINIZ/turkce-kit.git
```

Geliştirme için:

```bash
git clone https://github.com/KULLANICI_ADINIZ/turkce-kit.git
cd turkce-kit
pip install -e ".[dev]"
```

## Kullanım

### Büyük/küçük harf

```python
from turkce_kit import lower_tr, upper_tr, title_tr, capitalize_tr, equals_tr

upper_tr("ışık izmir")  # 'IŞIK İZMİR'
title_tr("ılık istanbul'da")  # 'Ilık İstanbul'da'  (ekler büyütülmez)
capitalize_tr("iSTANBUL")  # 'İstanbul'
equals_tr("IŞIK", "ışık")  # True
```

### Slug

```python
from turkce_kit import slugify, asciify

slugify("İstanbul'da Güzel Bir Gün!")  # 'istanbulda-guzel-bir-gun'
slugify("Merhaba Dünya", separator="_")  # 'merhaba_dunya'
slugify("Bugün hava çok güzel", max_length=12)  # 'bugun-hava' (kelime ortasından kesmez)
asciify("Çağrı Şükrü")  # 'Cagri Sukru'
```

### Alfabetik sıralama

```python
from turkce_kit import sort_tr, sort_key

sort_tr(["İzmir", "Ilgaz", "Çorum", "Bolu"])  # ['Bolu', 'Çorum', 'Ilgaz', 'İzmir']
sort_tr(kisiler, key=lambda k: k.soyad)  # nesneleri alana göre sırala
sorted(liste, key=sort_key)  # yerleşik sorted() ile de çalışır
```

### Sayıyı yazıya çevirme

Fatura, çek ve senetlerde tutarı yazıyla yazmak için:

```python
from turkce_kit import number_to_words, money_to_words, ordinal_tr

number_to_words(1984)  # 'bin dokuz yüz seksen dört'
number_to_words(1984, joined=True)  # 'bindokuzyüzseksendört'
money_to_words("1.234,50")  # 'bin iki yüz otuz dört lira elli kuruş'
money_to_words(3.5, "dolar", "sent")  # 'üç dolar elli sent'
ordinal_tr(4)  # 'dördüncü'
```

### Ek getirme

Şablon metinlerde değişkenlere doğru eki eklemek için (`f"{sehir}'de"` yazınca "Ankara'de" olmasın):

```python
from turkce_kit import ekle

ekle("Ankara", "de")  # "Ankara'da"
ekle("Zeynep", "e")  # "Zeynep'e"
ekle("Ordu", "i")  # "Ordu'yu"
ekle("Ali", "in")  # "Ali'nin"
ekle("2023", "de")  # "2023'te"   (sayının okunuşuna bakar: "üç" → -te)
ekle("kitap", "ler")  # "kitaplar"
```

Desteklenen ekler: `de`, `den`, `e`, `i`, `in`, `le`, `ler`.
Sınırlamalar için [`ek.py`](src/turkce_kit/ek.py) dosyasının başındaki açıklamaya bakın.

## Komut satırı

```bash
turkce slug "Ağaçlar ve Çiçekler"   # agaclar-ve-cicekler
turkce yazi 1984                    # bin dokuz yüz seksen dört
turkce yazi 4 --sira                # dördüncü
turkce para "1.250,75"              # bin iki yüz elli lira yetmiş beş kuruş
turkce ek İzmir de                  # İzmir'de
turkce buyuk istanbul               # İSTANBUL
turkce sira < isimler.txt           # dosyadaki satırları sıralar
```

## Claude ile kullanım

Depoda Claude için bir skill dosyası var:
[`.claude/skills/turkce-kit/SKILL.md`](.claude/skills/turkce-kit/SKILL.md).
Claude Code bu depoda çalışırken skill'i kendiliğinden yükler. Böylece Türkçe metin işlerken
`str.lower()` yerine `lower_tr()` kullanır, eklerin doğru hâlini seçer ve katkı kurallarına uyar.

Başka projelerde de kullanmak için klasörü kendi skill dizininize kopyalayın:

```bash
# Tüm projeleriniz için
cp -r .claude/skills/turkce-kit ~/.claude/skills/
```

Claude.ai'da kullanmak için `turkce-kit` klasörünü zip'leyip **Ayarlar → Yetenekler** bölümünden yükleyin.

## Test

```bash
python -m unittest discover -s tests
```

## Katkı

Katkılarınızı bekliyoruz! Başlamadan önce [CONTRIBUTING.md](CONTRIBUTING.md) dosyasını okuyun.
Bu proje [Davranış Kuralları](CODE_OF_CONDUCT.md)'na uyar. Güvenlik açıkları için [SECURITY.md](SECURITY.md).

Değişiklik geçmişi: [CHANGELOG.md](CHANGELOG.md)

## Lisans

[MIT](LICENSE)

---

## English

**turkce-kit** is a zero-dependency Python toolkit for Turkish text: correct case conversion
(dotted/dotless I), URL slugs, Turkish alphabetical sorting, number and currency to words,
and vowel-harmony-aware suffixes. See the examples above; the API names are in English.
