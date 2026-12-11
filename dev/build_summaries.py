"""Download Sefaria's Hebrew descriptions of every parasha and special day
into ../tora-summaries.json, so `tora -t` works offline.

The texts are Sefaria's own Hebrew topic descriptions, copied as is.
Each name maps to candidate Sefaria topic slugs; the first with a Hebrew
description wins. Rerun this to refresh the file.
"""
import json
import urllib.request
from pathlib import Path

OUT = Path(__file__).parent.parent / "tora_cli" / "data" / "tora-summaries.json"

PARASHOT = {
    "בראשית": ["bereshit"], "נח": ["noach"], "לך לך": ["lech-lecha"], "וירא": ["vayera"],
    "חיי שרה": ["chayei-sara", "chayei-sarah"], "תולדות": ["toldot"], "ויצא": ["vayetzei"],
    "וישלח": ["vayishlach"], "וישב": ["vayeshev"], "מקץ": ["miketz"], "ויגש": ["vayigash"],
    "ויחי": ["vayechi"], "שמות": ["shemot"], "וארא": ["vaera"], "בא": ["bo"],
    "בשלח": ["beshalach"], "יתרו": ["yitro"], "משפטים": ["mishpatim"], "תרומה": ["terumah"],
    "תצוה": ["tetzaveh"], "כי תשא": ["ki-tisa"], "ויקהל": ["vayakhel"], "פקודי": ["pekudei"],
    "ויקרא": ["vayikra"], "צו": ["tzav"], "שמיני": ["shmini", "shemini"], "תזריע": ["tazria"],
    "מצורע": ["metzora"], "אחרי מות": ["achrei-mot", "acharei-mot"], "קדושים": ["kedoshim"],
    "אמור": ["emor"], "בהר": ["behar"], "בחוקותי": ["bechukotai"], "במדבר": ["bamidbar"],
    "נשא": ["nasso", "naso"], "בהעלותך": ["behaalotcha", "beha'alotcha", "behaalotecha"],
    "שלח": ["shelach", "sh'lach"], "קרח": ["korach"], "חקת": ["chukat"],
    "בלק": ["balak"], "פינחס": ["pinchas"], "מטות": ["matot"], "מסעי": ["masei"],
    "דברים": ["devarim"], "ואתחנן": ["vaetchanan"], "עקב": ["eikev"], "ראה": ["re'eh", "reeh"],
    "שופטים": ["shoftim"], "כי תצא": ["ki-teitzei", "ki-tetzei"], "כי תבא": ["ki-tavo"],
    "נצבים": ["nitzavim"], "וילך": ["vayeilech", "vayelech"], "האזינו": ["ha'azinu", "haazinu"],
    "וזאת הברכה": ["v'zot-haberachah", "vezot-haberakhah", "vzot-haberachah"],
}

HOLIDAYS = {
    "ראש השנה": ["rosh-hashanah"], "צום גדליה": ["fast-of-gedaliah"], "יום כיפור": ["yom-kippur"],
    "סוכות": ["sukkot"], "שמיני עצרת": ["shemini-atzeret"], "חנוכה": ["chanukkah", "chanukah", "hanukkah"],
    "י׳ בטבת": ["asarah-betevet"], "ט״ו בשבט": ["tu-bishvat"],
    "תענית אסתר": ["fast-of-esther"], "פורים": ["purim"],
    "שושן פורים": ["shushan-purim", "purim"], "פסח": ["pesach", "passover"], "פסח שני": ["pesach-sheni"],
    "ל״ג בעומר": ["lag-baomer"], "שבועות": ["shavuot"],
    "י״ז בתמוז": ["shivah-asar-betammuz"], "ט׳ באב": ["tisha-bav"],
    "ט״ו באב": ["tu-bav"],
}


def describe(slug: str) -> str:
    url = "https://www.sefaria.org/api/v2/topics/" + urllib.request.quote(slug)
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            data = json.load(r)
    except Exception:
        return ""
    return ((data.get("description") or {}).get("he") or "").strip()


def build(table: dict, prefix: str) -> dict:
    out = {}
    for name, slugs in table.items():
        for slug in slugs:
            text = describe(prefix + slug)
            if text:
                out[name] = " ".join(text.split())
                break
        print(("ok   " if name in out else "MISS ") + name)
    return out


def main() -> None:
    data = {"source": "Sefaria topic descriptions (sefaria.org)",
            "parasha": build(PARASHOT, "parashat-"),
            "holiday": build(HOLIDAYS, "")}
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
