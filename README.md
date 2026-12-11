<div align="center">

# 📜 tora

**A short dvar Torah in your terminal.**

![Python](https://img.shields.io/badge/python-3.10+-3776AB?logo=python&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-cmd%20%7C%20Terminal-0078D6?logo=windows&logoColor=white)
![Sources](https://img.shields.io/badge/sources-Sefaria-c9a24a)
![License](https://img.shields.io/badge/license-MIT-green)

<img src="assets/demo.svg" alt="tora in the terminal" width="720">

</div>

## Usage

```text
tora        random dvar Torah
tora -s     short one
tora -l     long one (Gemara and Midrash stories)
tora -w     on this week's parasha
tora -t     summary of the parasha and today's holiday or fast
tora -p     plain text
tora /?     help
```

Quotes are in the original Hebrew and checked against [Sefaria](https://www.sefaria.org).

## Install

### Linux

```bash
pipx install git+https://github.com/DDDaniel18/tora-cli
```

No pipx? `sudo apt install pipx` (or `pip install --user pipx`), then run `pipx ensurepath` and open a new terminal.

### Windows

1. Install [Python 3.10+](https://www.python.org/downloads/) and tick **"Add python.exe to PATH"**.
2. In a terminal:
   ```bat
   pip install git+https://github.com/DDDaniel18/tora-cli
   ```
   No Git? Download the ZIP from **Code → Download ZIP**, extract it, and run `pip install .` inside the folder.
3. Open a **new** terminal and type `tora`.

> If Hebrew shows as boxes, set your terminal font to `Cascadia Mono, Noto Sans Hebrew`.
> If Hebrew comes out reversed, set `TORA_BIDI=native` (or `reverse`) to override the automatic detection.

## Credits

Texts and summaries from [Sefaria](https://www.sefaria.org), under their own licenses. Hebrew calendar by [pyluach](https://github.com/simlist/pyluach). Code under [MIT](LICENSE).
