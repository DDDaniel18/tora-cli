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

```bash
pipx install git+https://github.com/DDDaniel18/tora-cli
```

Works on Linux and Windows (Python 3.10+). If Hebrew comes out reversed, set `TORA_BIDI=native` or `TORA_BIDI=reverse`.

## Credits

Texts and summaries from [Sefaria](https://www.sefaria.org), under their own licenses. Hebrew calendar by [pyluach](https://github.com/simlist/pyluach). Code under [MIT](LICENSE).
