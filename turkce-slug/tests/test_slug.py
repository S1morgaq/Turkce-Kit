import unittest

from turkce_kit import asciify, slugify


class SlugTest(unittest.TestCase):
    def test_asciify(self):
        self.assertEqual(asciify("Çağrı Şükrü Öğün"), "Cagri Sukru Ogun")
        self.assertEqual(asciify("kâğıt"), "kagit")

    def test_basic(self):
        self.assertEqual(slugify("İstanbul'da Güzel Bir Gün!"), "istanbulda-guzel-bir-gun")
        self.assertEqual(slugify("IŞIK ve ılık"), "isik-ve-ilik")
        self.assertEqual(slugify("  --Çok   boşluk--  "), "cok-bosluk")

    def test_separator(self):
        self.assertEqual(slugify("Merhaba Dünya", separator="_"), "merhaba_dunya")

    def test_max_length(self):
        self.assertEqual(slugify("Bugün hava çok güzel", max_length=12), "bugun-hava")
        self.assertEqual(slugify("Bugün hava", max_length=10), "bugun-hava")

    def test_empty(self):
        self.assertEqual(slugify(""), "")
        self.assertEqual(slugify("!!!"), "")


if __name__ == "__main__":
    unittest.main()
