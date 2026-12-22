import contextlib
import io
import unittest

from turkce_kit.__main__ import main


def run(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = main(list(args))
    return code, out.getvalue().strip(), err.getvalue().strip()


class CliTest(unittest.TestCase):
    def test_slug(self):
        self.assertEqual(run("slug", "Ağaçlar", "ve", "Çiçekler")[1], "agaclar-ve-cicekler")

    def test_yazi(self):
        self.assertEqual(run("yazi", "1984")[1], "bin dokuz yüz seksen dört")
        self.assertEqual(run("yazi", "4", "--sira")[1], "dördüncü")

    def test_para(self):
        self.assertEqual(run("para", "12,50")[1], "on iki lira elli kuruş")

    def test_para_invalid(self):
        code, _, err = run("para", "abc")
        self.assertEqual(code, 1)
        self.assertIn("hata", err)

    def test_sira(self):
        self.assertEqual(run("sira", "zil", "çay", "cam")[1].splitlines(), ["cam", "çay", "zil"])

    def test_ek(self):
        self.assertEqual(run("ek", "Ankara", "de")[1], "Ankara'da")

    def test_case(self):
        self.assertEqual(run("buyuk", "istanbul")[1], "İSTANBUL")
        self.assertEqual(run("baslik", "ılık", "sabah")[1], "Ilık Sabah")


if __name__ == "__main__":
    unittest.main()
