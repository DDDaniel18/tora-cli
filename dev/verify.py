"""Check every tora entry against its source text on Sefaria.

For each entry the quoted Hebrew is compared with the original (nikud and
punctuation removed). The score is the share of the entry's word pairs that
appear in the source, so 100% means every two-word phrase is in the original.
Usage: python verify.py [file-filter]
"""
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
BIN = HERE.parent / "tora_cli" / "data"
CACHE = HERE / "cache"
CACHE.mkdir(exist_ok=True)

NIKUD = re.compile(r"[֑-ׇ]")
TAGS = re.compile(r"<[^>]+>")
NONWORD = re.compile(r"[^א-ת ]+")
SPELLING = {"אלוקים": "אלהים", "אלוקיך": "אלהיך", "אלוקיכם": "אלהיכם",
            "קב\"ה": "", "הקבה": "הקבה"}


def words(text: str) -> list[str]:
    text = TAGS.sub(" ", text).replace("\u05BE", " ").replace("&thinsp;", " ").replace("&nbsp;", " ")
    text = NIKUD.sub("", text)
    for a, b in SPELLING.items():
        text = text.replace(a, b)
    text = NONWORD.sub(" ", text)
    return [w for w in text.split() if len(w) > 1]


def flatten(x) -> str:
    if isinstance(x, list):
        return " ".join(flatten(i) for i in x)
    return x or ""


def fetch(ref: str) -> str:
    f = CACHE / (re.sub(r"[^\w]+", "_", ref) + ".txt")
    if f.exists():
        return f.read_text(encoding="utf-8")
    url = ("https://www.sefaria.org/api/v3/texts/"
           + urllib.parse.quote(ref) + "?version=hebrew")
    with urllib.request.urlopen(url, timeout=30) as r:
        data = json.load(r)
    if "error" in data or not data.get("versions"):
        raise ValueError(data.get("error", "no Hebrew version"))
    text = flatten(data["versions"][0]["text"])
    f.write_text(text, encoding="utf-8")
    return text


FINALS = str.maketrans("ךםןףץ", "כמנפצ")


def key(w: str) -> str:
    """Spelling-insensitive form: drop ו/י inside the word, unify final letters."""
    w = w.translate(FINALS)
    return w[0] + re.sub("[וי]", "", w[1:]) if len(w) > 2 else w


def score(entry: str, source: str) -> tuple[float, list[str]]:
    w = [key(x) for x in words(entry)]
    s = [key(x) for x in words(source)]
    pairs = set(zip(s, s[1:]))
    mine = list(zip(w, w[1:]))
    if not mine:
        return 0.0, []
    missing = [f"{a} {b}" for a, b in mine if (a, b) not in pairs]
    return 1 - len(missing) / len(mine), missing


def best_window(entry: str, source: str, extra: int = 15) -> str:
    """The stretch of the source that shares the most words with the entry."""
    mine = {key(x) for x in words(entry)}
    raw = NIKUD.sub("", TAGS.sub(" ", source).replace("\u05BE", " ")).split()
    keys = [key(NONWORD.sub("", x) or "-") for x in raw]
    n = min(len(raw), len(mine) + extra)
    best, at = -1, 0
    for i in range(0, max(1, len(raw) - n + 1)):
        hits = sum(k in mine for k in keys[i:i + n])
        if hits > best:
            best, at = hits, i
    return " ".join(raw[at:at + n])


def main() -> None:
    refs = json.loads((HERE / "refs.json").read_text(encoding="utf-8"))
    flt = sys.argv[1] if len(sys.argv) > 1 else ""
    for fname, table in refs.items():
        if flt not in fname:
            continue
        lines = [l for l in (BIN / fname).read_text(encoding="utf-8").splitlines() if l.strip()]
        print(f"\n## {fname}")
        for num, ref_list in table.items():
            line = lines[int(num) - 1].split("|")[-1]
            body = re.sub(r"\s*\([^()]*\)\s*$", "", line)
            if not ref_list:
                print(f"{num:>3}  ----  no text source: {body[:50]}")
                continue
            try:
                src = " ".join(fetch(r) for r in ref_list)
            except Exception as e:  # report and keep going
                print(f"{num:>3}  ERR   {ref_list}: {e}")
                continue
            pct, missing = score(body, src)
            print(f"{num:>3}  {pct:4.0%}  {', '.join(ref_list)}")
            if pct < 0.9:
                print("        mine:   " + body)
                print("        source: " + best_window(body, src))


if __name__ == "__main__":
    main()
