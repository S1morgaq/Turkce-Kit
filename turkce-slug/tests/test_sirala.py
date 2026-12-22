import unittest

from turkce_kit import sort_key, sort_tr


class SiralaTest(unittest.TestCase):
    def test_alphabet_order(self):
        words = [
            "zil",
            "ütü",
            "uzay",
            "şeker",
            "su",
            "öykü",
            "ozan",
            "ilaç",
            "ılık",
            "ıhlamur",
            "çay",
            "cam",
        ]
        self.assertEqual(
            sort_tr(words),
            [
                "cam",
                "çay",
                "ıhlamur",
                "ılık",
                "ilaç",
                "ozan",
                "öykü",
                "su",
                "şeker",
                "uzay",
                "ütü",
                "zil",
            ],
        )

    def test_case_insensitive(self):
        self.assertEqual(
            sort_tr(["İzmir", "Ilgaz", "Çorum", "Bolu"]), ["Bolu", "Çorum", "Ilgaz", "İzmir"]
        )

    def test_digits_first_and_reverse(self):
        self.assertEqual(sort_tr(["b", "1a", "a"]), ["1a", "a", "b"])
        self.assertEqual(sort_tr(["a", "ç", "c"], reverse=True), ["ç", "c", "a"])

    def test_key_function(self):
        people = [{"ad": "Şule"}, {"ad": "Selin"}, {"ad": "Çağla"}]
        self.assertEqual(
            [p["ad"] for p in sort_tr(people, key=lambda p: p["ad"])], ["Çağla", "Selin", "Şule"]
        )

    def test_sort_key_with_builtin_sorted(self):
        self.assertEqual(sorted(["ğ", "g", "h"], key=sort_key), ["g", "ğ", "h"])


if __name__ == "__main__":
    unittest.main()
