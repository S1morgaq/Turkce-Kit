import unittest

from turkce_kit import capitalize_tr, equals_tr, lower_tr, title_tr, upper_tr


class HarfTest(unittest.TestCase):
    def test_lower(self):
        self.assertEqual(lower_tr("IŞIK İZMİR"), "ışık izmir")

    def test_upper(self):
        self.assertEqual(upper_tr("ışık izmir"), "IŞIK İZMİR")

    def test_capitalize(self):
        self.assertEqual(capitalize_tr("iSTANBUL"), "İstanbul")
        self.assertEqual(capitalize_tr("ılgaz"), "Ilgaz")
        self.assertEqual(capitalize_tr(""), "")

    def test_title(self):
        self.assertEqual(title_tr("ılık istanbul'da"), "Ilık İstanbul'da")
        self.assertEqual(title_tr("İSTANBUL'DA BİR GÜN"), "İstanbul'da Bir Gün")

    def test_equals(self):
        self.assertTrue(equals_tr("IŞIK", "ışık"))
        self.assertFalse(equals_tr("IŞIK", "işik"))


if __name__ == "__main__":
    unittest.main()
