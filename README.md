<div align="center">

# 📜 tora

**A short dvar Torah in your terminal.**

![Python](https://img.shields.io/badge/python-3.10+-3776AB?logo=python&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-cmd%20%7C%20Terminal-0078D6?logo=windows&logoColor=white)
![Sources](https://img.shields.io/badge/sources-Sefaria-c9a24a)
![License](https://img.shields.io/badge/license-MIT-green)

<img src="assets/preview.svg" alt="tora in the terminal" width="720">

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

1. Install [Python 3.10+](https://www.python.org/downloads/) and tick **"Add python.exe to PATH"**.
2. Download the repo and install the dependency:
   ```bat
   git clone https://github.com/DDDaniel18/tora-cli.git
   cd tora-cli
   pip install -r requirements.txt
   ```
   No Git? Use **Code → Download ZIP** and extract it.
3. Add the folder to your PATH: press <kbd>Win</kbd>, search **"Edit environment variables for your account"** → **Path** → **Edit** → **New** → paste the folder path → **OK**.
4. Open a **new** terminal and type `tora`.

> If Hebrew shows as boxes, set your terminal font to `Cascadia Mono, Noto Sans Hebrew`.

## Credits

Texts and summaries from [Sefaria](https://www.sefaria.org), under their own licenses. Hebrew calendar by [pyluach](https://github.com/simlist/pyluach). Code under [MIT](LICENSE).
