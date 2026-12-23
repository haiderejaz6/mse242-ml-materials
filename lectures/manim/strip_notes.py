"""Copy a deck without its speaker notes (they contain the answers). usage: strip_notes.py deck.html public.html"""
import re
import sys

NOTES = re.compile(r'<aside class="notes" data-markdown="">.*?</aside>', re.S)


def strip(html):
    return NOTES.sub("", html)


if __name__ == "__main__":
    src, dst = sys.argv[1:3]
    with open(src, encoding="utf-8") as f:
        text = f.read()
    with open(dst, "w", encoding="utf-8") as f:
        f.write(strip(text))
    print(dst, len(NOTES.findall(text)), "notes removed")
