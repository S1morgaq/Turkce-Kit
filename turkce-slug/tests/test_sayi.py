import unittest
from decimal import Decimal

from turkce_kit import money_to_words, number_to_words, ordinal_tr


class NumberToWordsTest(unittest.TestCase):
    def test_small(self):
        cases = {
            0: "sıfır",
            7: "yedi",
            10: "on",
            19: "on dokuz",
            100: "yüz",
            101: "yüz bir",
            999: "dokuz yüz doksan dokuz",
        }
        for n, expected in cases.items():
            with self.subTest(n=n):
                self.assertEqual(number_to_words(n), expected)

    def test_thousands(self):
        self.assertEqual(number_to_words(1000), "bin")
        self.assertEqual(number_to_words(1984), "bin dokuz yüz seksen dört")
        self.assertEqual(number_to_words(2000), "iki bin")
        self.assertEqual(number_to_words(1_001_000), "bir milyon bin")
        self.assertEqual(number_to_words(5_000_000_000), "beş milyar")

    def test_negative_and_joined(self):
        self.assertEqual(number_to_words(-42), "eksi kırk iki")
        self.assertEqual(number_to_words(1984, joined=True), "bindokuzyüzseksendört")

    def test_type_errors(self):
        with self.assertRaises(TypeError):
            number_to_words(1.5)  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            number_to_words(True)


class MoneyTest(unittest.TestCase):
    def test_formats(self):
        self.assertEqual(money_to_words("1.234,50"), "bin iki yüz otuz dört lira elli kuruş")
        self.assertEqual(money_to_words(1234.5), "bin iki yüz otuz dört lira elli kuruş")
        self.assertEqual(money_to_words(Decimal("0.05")), "beş kuruş")
        self.assertEqual(money_to_words(0), "sıfır lira")
        self.assertEqual(money_to_words(100), "yüz lira")

    def test_rounding_and_units(self):
        self.assertEqual(money_to_words("9,999"), "on lira")
        self.assertEqual(money_to_words(3.5, "dolar", "sent"), "üç dolar elli sent")
        self.assertEqual(money_to_words(-12), "eksi on iki lira")

    def test_invalid(self):
        with self.assertRaises(ValueError):
            money_to_words("abc")


class OrdinalTest(unittest.TestCase):
    def test_ordinals(self):
        cases = {
            1: "birinci",
            2: "ikinci",
            3: "üçüncü",
            4: "dördüncü",
            6: "altıncı",
            9: "dokuzuncu",
            10: "onuncu",
            40: "kırkıncı",
            100: "yüzüncü",
            1000: "bininci",
            24: "yirmi dördüncü",
        }
        for n, expected in cases.items():
            with self.subTest(n=n):
                self.assertEqual(ordinal_tr(n), expected)


if __name__ == "__main__":
    unittest.main()
