"""Collect more divrei Torah per parasha from Sefaria's curated sources.

For each parasha, Sefaria lists curated sources on its topic page. Bible verses
and source sheets are skipped; the rest (Rashi, Midrash, Talmud, commentators)
are fetched in their original Hebrew, copied verbatim (nikud removed so the
terminal can draw them), and kept if they are a readable length.
Output: ../tora-parasha-sources.json  {parasha: [{"ref": ..., "text": ...}]}
"""
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

from build_summaries import PARASHOT

OUT = Path(__file__).parent.parent / "tora_cli" / "data" / "tora-parasha-sources.json"
NIKUD = re.compile(r"[֑-ׇ]")
TAGS = re.compile(r"<[^>]+>")
MIN_LEN, MAX_LEN, PER_PARASHA = 60, 650, 8
TANAKH_BOOKS = ("Genesis Exodus Leviticus Numbers Deuteronomy Joshua Judges Samuel Kings Isaiah "
                "Jeremiah Ezekiel Hosea Joel Amos Obadiah Jonah Micah Nahum Habakkuk Zephaniah "
                "Haggai Zechariah Malachi Psalms Proverbs Job Song Ruth Lamentations Ecclesiastes "
                "Esther Daniel Ezra Nehemiah Chronicles").split()
# translations, grammar and word-meaning commentaries, and legal midrash: not divrei Torah
SKIP = ("Onkelos", "Targum", "Ibn Ezra", "Ralbag", "Radak", "Sifra", "Minchat Shai", "Siftei Chakhamim",
        "Mizrachi", "Gur Aryeh", "Tur HaArokh", "Daat Zekenim", "Chizkuni", "Rashbam", "Sforno",
        "Shadal", "Malbim", "Abarbanel", "Mekhilta", "Sifrei", "Shulchan", "Mishneh Torah", "Tosafot")


def wanted(ref: str) -> bool:
    words = ref.replace(",", " ").split()
    if any(w in TANAKH_BOOKS for w in words[:2]) and " on " not in ref:
        return False
    return not any(ref.startswith(x) or f"{x} on" in ref for x in SKIP)


def get(url: str) -> dict:
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)


def flatten(x) -> str:
    return " ".join(flatten(i) for i in x) if isinstance(x, list) else (x or "")


def clean(text: str) -> str:
    text = TAGS.sub(" ", text).replace("־", " ")
    text = re.sub(r"&\w+;", " ", text)
    return " ".join(NIKUD.sub("", text).split())


def topic_refs(slugs: list[str]) -> list[str]:
    for slug in slugs:
        try:
            d = get(f"https://www.sefaria.org/api/v2/topics/parashat-{urllib.parse.quote(slug)}?with_refs=1")
        except Exception:
            continue
        refs = d.get("refs", {}).get("about", {}).get("refs", [])
        if refs:
            out = []
            for r in refs:
                ref = r.get("ref", "")
                if r.get("is_sheet") or not wanted(ref) or ref in out:
                    continue
                out.append(ref)
            return out
    return []


def text_of(ref: str) -> tuple[str, str]:
    d = get("https://www.sefaria.org/api/v3/texts/" + urllib.parse.quote(ref) + "?version=hebrew")
    if not d.get("versions"):
        return "", ""
    return d.get("heRef", ref), clean(flatten(d["versions"][0]["text"]))


def main() -> None:
    data = {}
    for name, slugs in PARASHOT.items():
        items = []
        for ref in topic_refs(slugs):
            try:
                he_ref, text = text_of(ref)
            except Exception:
                continue
            if MIN_LEN <= len(text) <= MAX_LEN:
                items.append({"ref": he_ref, "text": text})
            if len(items) >= PER_PARASHA:
                break
        data[name] = items
        print(f"{len(items)}  {name}")
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
