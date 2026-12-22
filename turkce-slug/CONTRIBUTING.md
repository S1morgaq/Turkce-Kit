# Katkı Rehberi

turkce-kit'e katkıda bulunmak istediğiniz için teşekkürler! 🎉

## Nasıl katkıda bulunabilirim?

- **Hata bildirin:** Yanlış sonuç veren bir kelime veya sayı mı buldunuz?
  [Hata bildirimi](../../issues/new?template=hata_bildirimi.yml) açın. Girdiyi, beklenen ve
  gerçek çıktıyı yazmanız yeterli.
- **Özellik önerin:** [Özellik isteği](../../issues/new?template=ozellik_istegi.yml) açın.
- **Kod gönderin:** `good first issue` etiketli konular başlamak için iyidir.
- **Dokümantasyonu geliştirin:** Yazım hataları, daha iyi örnekler, İngilizce çeviri.

## Geliştirme ortamı

```bash
git clone https://github.com/KULLANICI_ADINIZ/turkce-kit.git
cd turkce-kit
python -m venv .venv
# Windows: .venv\Scripts\activate   macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
```

## Değişiklik yaparken

1. Ana daldan yeni bir dal açın: `git checkout -b duzeltme/ordu-eki`
2. Kodu değiştirin ve **test ekleyin**. Dilbilgisi kurallarıyla ilgili her düzeltmenin,
   hatayı gösteren bir test örneği olmalı.
3. Kontrolleri çalıştırın:

   ```bash
   python -m unittest discover -s tests
   ruff check .
   ruff format --check .
   ```

4. `CHANGELOG.md` dosyasının `[Yayımlanmamış]` bölümüne kısa bir not ekleyin.
5. Pull request açın ve şablonu doldurun.

## Kod kuralları

- Kütüphanenin **dış bağımlılığı yoktur**; bu böyle kalmalı.
- Herkese açık her fonksiyonun tip ipuçları ve örnek içeren bir docstring'i olmalı.
  Docstring örnekleri testlerde çalıştırılır.
- Fonksiyon adları İngilizce, açıklamalar ve hata mesajları Türkçedir.
- Python 3.9 ile uyumlu kalın.

## Commit mesajları

Kısa ve açıklayıcı olsun, şimdiki zamanla yazın:

```
ek: ünlüyle biten sayılarda belirtme eki düzeltildi
sayi: katrilyon desteği eklendi
```

## Dilbilgisi kaynakları

Dil kurallarında [TDK Yazım Kılavuzu](https://tdk.gov.tr/) esas alınır. Bir kuralın
istisnası varsa PR açıklamasında kaynağı belirtin.
