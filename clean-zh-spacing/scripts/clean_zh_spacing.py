#!/usr/bin/env python3
"""Normalize Chinese copy spacing without damaging English phrases."""

from __future__ import annotations

import argparse
import pathlib
import re
import string
import sys

CJK = r"\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff"
ASCII_ALNUM = r"A-Za-z0-9"

# Do not include CR or LF: paragraph and line breaks must survive unchanged.
INLINE_SPACE_CHARS = r" \t\u00a0\u1680\u2000-\u200a\u202f\u205f\u3000"
INLINE_SPACES = re.compile(rf"[{INLINE_SPACE_CHARS}]+")
TRAILING_SPACES = re.compile(rf"[{INLINE_SPACE_CHARS}]+(?=\r?$)", re.MULTILINE)

FULLWIDTH_SYMBOLS = (
    "，。！？；：、（）《》〈〉【】〔〕［］｛｝「」『』“”‘’"
    "—…·￥％＃＠＆＊＋－＝／＼｜～"
)
FULLWIDTH_SYMBOL_CLASS = re.escape(FULLWIDTH_SYMBOLS)
ASCII_SYMBOL_CLASS = re.escape(string.punctuation)

FULLWIDTH_SYMBOL_SPACING = re.compile(rf" *([{FULLWIDTH_SYMBOL_CLASS}]) *")
CJK_TO_CJK = re.compile(rf"(?<=[{CJK}]) +(?=[{CJK}])")
CJK_TO_ASCII = re.compile(rf"(?<=[{CJK}]) +(?=[{ASCII_ALNUM}])")
ASCII_TO_CJK = re.compile(rf"(?<=[{ASCII_ALNUM}]) +(?=[{CJK}])")

# If a half-width symbol touches Chinese on either side, compact both sides.
CJK_THEN_ASCII_SYMBOL = re.compile(
    rf"(?<=[{CJK}]) *([{ASCII_SYMBOL_CLASS}]) *"
)
ASCII_SYMBOL_THEN_CJK = re.compile(
    rf" *([{ASCII_SYMBOL_CLASS}]) *(?=[{CJK}])"
)

# Keep numeric punctuation compact even when the input contains stray spaces.
NUMERIC_PUNCTUATION = re.compile(r"(?<=\d) *([,.:/\-]) *(?=\d)")
SPACE_BEFORE_ASCII_CLOSER = re.compile(r" +(?=[,.;:!?%\)\]\}])")
SPACE_AFTER_ASCII_OPENER = re.compile(r"(?<=[\(\[\{]) +")
CURRENCY_TO_NUMBER = re.compile(r"(?<=[$¥]) +(?=\d)")

# Conservative fill rules. Periods are deliberately excluded because domains,
# versions, decimals, abbreviations, and file names make them ambiguous.
FILL_AFTER_ASCII_MARK = re.compile(
    r"(?<=[A-Za-z0-9\)\]\}])([,;!?])(?=[A-Za-z])"
)
FILL_AFTER_ASCII_COLON = re.compile(
    r"(?<=[A-Za-z\)\]\}])(:)(?=[A-Za-z0-9])"
)


def clean_text(text: str, *, fill_ascii_punctuation: bool = True) -> str:
    """Normalize inline spaces while preserving line breaks and English phrases."""
    text = INLINE_SPACES.sub(" ", text)
    text = TRAILING_SPACES.sub("", text)

    text = FULLWIDTH_SYMBOL_SPACING.sub(r"\1", text)
    text = NUMERIC_PUNCTUATION.sub(r"\1", text)

    text = CJK_THEN_ASCII_SYMBOL.sub(r"\1", text)
    text = ASCII_SYMBOL_THEN_CJK.sub(r"\1", text)
    text = CJK_TO_CJK.sub("", text)
    text = CJK_TO_ASCII.sub("", text)
    text = ASCII_TO_CJK.sub("", text)

    text = SPACE_BEFORE_ASCII_CLOSER.sub("", text)
    text = SPACE_AFTER_ASCII_OPENER.sub("", text)
    text = CURRENCY_TO_NUMBER.sub("", text)

    if fill_ascii_punctuation:
        text = FILL_AFTER_ASCII_MARK.sub(r"\1 ", text)
        text = FILL_AFTER_ASCII_COLON.sub(r"\1 ", text)

    return text


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Normalize full-width and half-width spaces and punctuation spacing "
            "in Chinese copy."
        )
    )
    parser.add_argument("files", nargs="*", help="Text files to clean. Reads stdin when omitted.")
    parser.add_argument("--in-place", action="store_true", help="Rewrite files in place.")
    parser.add_argument(
        "--no-fill",
        action="store_true",
        help="Do not add conservative spaces after half-width English punctuation.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if not args.files:
        sys.stdout.write(
            clean_text(sys.stdin.read(), fill_ascii_punctuation=not args.no_fill)
        )
        return 0

    for filename in args.files:
        path = pathlib.Path(filename)
        original = path.read_text(encoding="utf-8")
        cleaned = clean_text(
            original, fill_ascii_punctuation=not args.no_fill
        )
        if args.in_place:
            path.write_text(cleaned, encoding="utf-8")
        else:
            sys.stdout.write(cleaned)
            if not cleaned.endswith("\n"):
                sys.stdout.write("\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
