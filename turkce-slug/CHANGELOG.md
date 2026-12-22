# Değişiklik Günlüğü

Bu projedeki önemli değişiklikler bu dosyada tutulur.
Biçim [Keep a Changelog](https://keepachangelog.com/tr-TR/1.1.0/) esas alınır ve proje
[Anlamsal Sürümleme](https://semver.org/lang/tr/) kullanır.

## [Yayımlanmamış]

### Eklendi
- Claude için `turkce-kit` skill dosyası (`.claude/skills/turkce-kit/SKILL.md`).

## [0.2.0] - 2026-12-22

### Eklendi
- `sayi` modülü: `number_to_words`, `money_to_words` ve `ordinal_tr`.
- `ek` modülü: ünlü uyumu ve ünsüz benzeşmesine göre ek getiren `ekle`; sayıların okunuşunu da hesaba katar.
- `sirala` modülü: Türk alfabesine göre `sort_tr` ve `sort_key`.
- `harf` modülüne `capitalize_tr`, `title_tr` ve `equals_tr`.
- `turkce` komut satırı aracı; `slug`, `yazi`, `para`, `sira`, `ek`, `buyuk`, `kucuk`, `baslik`, `ilk` alt komutları.
- Tip bilgisi (`py.typed`), docstring örneklerinin testlerde çalıştırılması.
- GitHub Actions CI, issue/PR şablonları, katkı rehberi, davranış kuralları ve güvenlik politikası.

### Değişti
- Paketin adı `turkce-slug` yerine `turkce-kit` oldu.
- En düşük Python sürümü 3.9.

## [0.1.0] - 2026-12-22

### Eklendi
- İlk sürüm: `slugify`, `asciify`, `lower_tr`, `upper_tr`.

[Yayımlanmamış]: https://github.com/KULLANICI_ADINIZ/turkce-kit/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/KULLANICI_ADINIZ/turkce-kit/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/KULLANICI_ADINIZ/turkce-kit/releases/tag/v0.1.0
