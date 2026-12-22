"""Docstring'lerdeki örneklerin gerçekten çalıştığını doğrular."""

import doctest

import turkce_kit
from turkce_kit import ek, harf, sayi, sirala, slug


def load_tests(loader, tests, ignore):
    for module in (turkce_kit, ek, harf, sayi, sirala, slug):
        tests.addTests(doctest.DocTestSuite(module))
    return tests
