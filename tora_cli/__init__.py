"""Print a random dvar Torah as a framed card in the terminal.

Most terminals (Windows cmd/Terminal, xterm, Alacritty, kitty) draw text left
to right, so each Hebrew line is reversed here (keeping Latin/number runs in
order and mirroring brackets). GNOME Terminal and Konsole reorder Hebrew
themselves, so there the text is left as is. Override with the TORA_BIDI
environment variable: "reverse" or "native".
"""
import argparse
import json
import os
import random
import re
import shutil
import sys
import textwrap
from pathlib import Path

MIRROR = str.maketrans("()[]{}<>", ")(][}{><")
LTR_RUN = re.compile(r"[A-Za-z0-9]+(?:[.:,\-][A-Za-z0-9]+)*")
SOURCE = re.compile(r"\s*\(([^()]*)\)\s*$")
DATA = Path(__file__).parent / "data"
SHORT_MAX = 90  # characters; entries in tora.txt up to this length count as short

GOLD, TITLE, TEXT, DIM, RESET = (
    "\x1b[38;2;201;162;74m", "\x1b[1;38;2;230;194;110m", "\x1b[97m",
    "\x1b[3;38;2;140;140;150m", "\x1b[0m",
)


def terminal_does_bidi() -> bool:
    mode = os.environ.get("TORA_BIDI", "auto").lower()
    if mode in ("native", "reverse"):
        return mode == "native"
    if os.name == "nt":
        return False
    # VTE-based terminals (GNOME Terminal, Tilix...) and Konsole do bidi by default
    return bool(os.environ.get("VTE_VERSION") or os.environ.get("KONSOLE_VERSION"))


NATIVE_BIDI = terminal_does_bidi()


def visual(line: str) -> str:
    if NATIVE_BIDI:
        return line
    parts, pos = [], 0
    for m in LTR_RUN.finditer(line):
        parts.append(line[pos:m.start()][::-1].translate(MIRROR))
        parts.append(m.group())
        pos = m.end()
    parts.append(line[pos:][::-1].translate(MIRROR))
    return "".join(reversed(parts))


def load(name: str) -> list[str]:
    text = (DATA / name).read_text(encoding="utf-8")
    return [l.strip() for l in text.splitlines() if l.strip()]


def hebrew_today() -> tuple[str, str | None, str | None]:
    """Today's Hebrew date, this week's parasha and today's special day (Israel)."""
    try:
        from pyluach import dates, parshios
    except ImportError:
        return "", None, None
    today = dates.HebrewDate.today()
    return (today.hebrew_date_string(),
            parshios.getparsha_string(today, israel=True, hebrew=True),
            today.holiday(israel=True, hebrew=True))


def load_json(name: str) -> dict:
    path = DATA / name
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def card(text: str, source: str, inner: int, color: bool,
         heading: str = "דבר תורה", footer: str = "") -> list[str]:
    c = (lambda code, s: f"{code}{s}{RESET}") if color else (lambda code, s: s)
    pad = 3
    width = inner + 2 * pad
    title = f" {visual(heading)} "
    top = c(GOLD, "╭" + "─" * (width - len(title) - 2)) + c(TITLE, title) + c(GOLD, "──╮")
    side = c(GOLD, "│")

    def row(s: str = "", style: str = TEXT) -> str:
        return f"{side}{' ' * pad}{c(style, s.rjust(inner))}{' ' * pad}{side}"

    rows = [top, row()]
    rows += [row(visual(l)) for l in textwrap.wrap(text, inner)]
    if source:
        rows.append(row())
        rows += [row(visual(l), DIM) for l in textwrap.wrap(f"— {source}", inner)]
    rows.append(row())
    if footer:
        foot = f" {visual(footer)} "
        rows.append(c(GOLD, "╰" + "─" * (width - len(foot) - 2)) + c(DIM, foot) + c(GOLD, "──╯"))
    else:
        rows.append(c(GOLD, "╰" + "─" * width + "╯"))
    return rows


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(prog="tora", description="Print a random dvar Torah.")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("-s", "--short", action="store_true", help="a short one")
    group.add_argument("-l", "--long", action="store_true", help="a long one")
    group.add_argument("-w", "--week", action="store_true", help="one on this week's parasha")
    group.add_argument("-t", "--today", action="store_true",
                       help="summary of this week's parasha, and of today's special day if any")
    parser.add_argument("-p", "--plain", action="store_true", help="no frame or colors")
    # cmd convention: "tora /?" (also -? and ?) shows the help
    argv = ["-h" if a in ("/?", "-?", "?") else a for a in sys.argv[1:]]
    args = parser.parse_args(argv)

    date, parasha, holiday = hebrew_today()
    footer = " · ".join(x for x in (f"פרשת {parasha}" if parasha else "", date) if x)
    cards = []  # (heading, text, source)

    if args.today:
        summaries = load_json("tora-summaries.json")
        if holiday and holiday in summaries.get("holiday", {}):
            cards.append((holiday, summaries["holiday"][holiday], "ספריא"))
        for name in (parasha or "").split(", "):
            if name in summaries.get("parasha", {}):
                cards.append((f"פרשת {name}", summaries["parasha"][name], "ספריא"))
        if not cards:
            sys.exit("אין סיכום זמין להיום.")
    else:
        heading = "דבר תורה"
        if args.week:
            if not parasha:
                sys.exit("השבת אין פרשה רגילה (חג), נסה בלי -w.")
            name = random.choice(parasha.split(", "))  # double parasha: pick one
            weekly = dict(l.split("|", 1) for l in load("tora-parasha.txt"))
            entries = [weekly[name]] + [f"{x['text']} ({x['ref']})"
                                        for x in load_json("tora-parasha-sources.json").get(name, [])]
            heading = f"דבר תורה לפרשת {name}"
        elif args.long:
            entries = load("tora-long.txt")
        elif args.short:
            entries = [e for e in load("tora.txt") if len(e) <= SHORT_MAX]
        else:
            entries = load("tora.txt")
        entry = random.choice(entries)
        m = SOURCE.search(entry)
        text, source = (entry[:m.start()], m.group(1)) if m else (entry, "")
        cards.append((heading, text, source))

    cols = shutil.get_terminal_size().columns

    if args.plain:
        width = max(20, min(cols - 4, 90))
        for heading, text, source in cards:
            print()
            for line in textwrap.wrap(f"{text} ({source})" if source else text, width):
                print(visual(line).rjust(width))
        print()
        return

    color = sys.stdout.isatty() and "NO_COLOR" not in os.environ
    if color and os.name == "nt":
        os.system("")  # turns on ANSI colors in the classic Windows console
    inner = max(20, min(cols - 12, 68))
    for heading, text, source in cards:
        print()
        for line in card(text, source, inner, color, heading, footer):
            print("  " + line)
    print()


if __name__ == "__main__":
    main()
