import unittest

from turkce_kit import ekle


class EkTest(unittest.TestCase):
    def test_proper_nouns(self):
        cases = [
            ("Ankara", "de", "Ankara'da"),
            ("İzmir", "de", "İzmir'de"),
            ("Zeynep", "de", "Zeynep'te"),
            ("Konya", "den", "Konya'dan"),
            ("Paris", "e", "Paris'e"),
            ("Ordu", "e", "Ordu'ya"),
            ("Ordu", "i", "Ordu'yu"),
            ("Bursa", "i", "Bursa'yı"),
            ("Mehmet", "i", "Mehmet'i"),
            ("Ali", "in", "Ali'nin"),
            ("Türkiye", "in", "Türkiye'nin"),
            ("Ayşe", "le", "Ayşe'yle"),
            ("Burak", "le", "Burak'la"),
        ]
        for word, suffix, expected in cases:
            with self.subTest(word=word, suffix=suffix):
                self.assertEqual(ekle(word, suffix), expected)

    def test_numbers(self):
        cases = [
            ("3", "de", "3'te"),
            ("5", "e", "5'e"),
            ("6", "i", "6'yı"),
            ("10", "de", "10'da"),
            ("40", "de", "40'ta"),
            ("100", "den", "100'den"),
            ("2023", "de", "2023'te"),
            ("1", "in", "1'in"),
        ]
        for word, suffix, expected in cases:
            with self.subTest(word=word, suffix=suffix):
                self.assertEqual(ekle(word, suffix), expected)

    def test_common_nouns(self):
        self.assertEqual(ekle("kitap", "ler"), "kitaplar")
        self.assertEqual(ekle("ev", "de"), "evde")
        self.assertEqual(ekle("okul", "den"), "okuldan")
        self.assertEqual(ekle("ağaç", "de"), "ağaçta")

    def test_apostrophe_override(self):
        self.assertEqual(ekle("Ankara", "de", apostrophe=False), "Ankarada")
        self.assertEqual(ekle("kitap", "ler", apostrophe=True), "kitap'lar")

    def test_errors(self):
        with self.assertRaises(ValueError):
            ekle("Ankara", "xyz")
        with self.assertRaises(ValueError):
            ekle("", "de")


if __name__ == "__main__":
    unittest.main()
