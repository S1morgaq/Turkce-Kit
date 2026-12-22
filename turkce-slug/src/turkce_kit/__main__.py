"""Komut satırı arayüzü.

turkce slug "İstanbul'da Güzel Bir Gün"
turkce yazi 1984
turkce para "1.234,50"
turkce sira < isimler.txt
turkce ek Ankara de
turkce buyuk istanbul
"""

from __future__ import annotations

import argparse
import sys

from . import (
    SUFFIXES,
    __version__,
    capitalize_tr,
    ekle,
    lower_tr,
    money_to_words,
    number_to_words,
    ordinal_tr,
    slugify,
    sort_tr,
    title_tr,
    upper_tr,
)


def _inputs(values: list[str]) -> list[str]:
    """Argüman verilmişse onu, verilmemişse stdin satırlarını döndürür."""
    if values:
        return [" ".join(values)]
    return [line for line in sys.stdin.read().splitlines() if line.strip()]


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="turkce", description="Türkçe metin araçları.")
    parser.add_argument("--version", action="version", version=f"turkce-kit {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("slug", help="Metni URL dostu slug'a çevirir")
    p.add_argument("text", nargs="*")
    p.add_argument("-s", "--separator", default="-")
    p.add_argument("-m", "--max-length", type=int, default=None)

    p = sub.add_parser("yazi", help="Sayıyı yazıya çevirir")
    p.add_argument("number", type=int)
    p.add_argument("-b", "--bitisik", action="store_true", help="Bitişik yaz (çek usulü)")
    p.add_argument("-o", "--sira", action="store_true", help="Sıra sayısı (birinci, ikinci…)")

    p = sub.add_parser("para", help="Para tutarını yazıya çevirir")
    p.add_argument("amount")
    p.add_argument("-b", "--bitisik", action="store_true")
    p.add_argument("--birim", default="lira")
    p.add_argument("--alt-birim", default="kuruş")

    p = sub.add_parser("sira", help="Satırları Türk alfabesine göre sıralar")
    p.add_argument("items", nargs="*")
    p.add_argument("-r", "--ters", action="store_true")

    p = sub.add_parser("ek", help="Kelimeye ünlü uyumuna uygun ek getirir")
    p.add_argument("word")
    p.add_argument("suffix", choices=list(SUFFIXES))

    for name, help_text in [
        ("buyuk", "Büyük harfe çevirir"),
        ("kucuk", "Küçük harfe çevirir"),
        ("baslik", "Her kelimenin ilk harfini büyütür"),
        ("ilk", "Yalnızca ilk harfi büyütür"),
    ]:
        p = sub.add_parser(name, help=help_text)
        p.add_argument("text", nargs="*")

    return parser


_CASE_FUNCS = {"buyuk": upper_tr, "kucuk": lower_tr, "baslik": title_tr, "ilk": capitalize_tr}


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)

    try:
        if args.command == "slug":
            for line in _inputs(args.text):
                print(slugify(line, separator=args.separator, max_length=args.max_length))
        elif args.command == "yazi":
            if args.sira:
                print(ordinal_tr(args.number))
            else:
                print(number_to_words(args.number, joined=args.bitisik))
        elif args.command == "para":
            print(money_to_words(args.amount, args.birim, args.alt_birim, joined=args.bitisik))
        elif args.command == "sira":
            items = args.items or _inputs([])
            print("\n".join(sort_tr(items, reverse=args.ters)))
        elif args.command == "ek":
            print(ekle(args.word, args.suffix))
        else:
            func = _CASE_FUNCS[args.command]
            for line in _inputs(args.text):
                print(func(line))
    except ValueError as exc:
        print(f"hata: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
