<div align="center">

# 📜 tora

**A short dvar Torah in your terminal, every time you type `tora`.**

Original Hebrew sources · weekly parasha · Hebrew date · holidays and fast days

![Python](https://img.shields.io/badge/python-3.10+-3776AB?logo=python&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-cmd%20%7C%20Terminal-0078D6?logo=windows&logoColor=white)
![Sources](https://img.shields.io/badge/sources-Sefaria-c9a24a)
![License](https://img.shields.io/badge/license-MIT-green)

<img src="assets/preview.svg" alt="tora showing a dvar Torah card in the terminal" width="720">

</div>

---

## ✨ Features

| | |
|---|---|
| 🎴 **Card view** | A framed, colored card with the source on its own line and the Hebrew date in the border |
| 📖 **Weekly parasha** | `tora -w` picks a dvar Torah on this week's parasha (Israel schedule) |
| 🗓️ **Today** | `tora -t` summarizes this week's parasha, plus today's holiday or fast day if there is one |
| ✂️ **Short or long** | `-s` for a one-liner, `-l` for a full story from the Gemara or Midrash |
| ✅ **Checked sources** | Every quote is compared with the original Hebrew text on Sefaria |
| ↔️ **Hebrew that reads right** | The console draws text left to right, so `tora` lays out each line for you |

## 🚀 Setting it up on your PC

It takes about five minutes. You need Windows 10 or 11.

### 1. Install Python

Check whether you already have it: open **Command Prompt** (press <kbd>Win</kbd>, type `cmd`, press Enter) and run:

```bat
python --version
```

If you see `Python 3.10` or higher, skip to step 2. Otherwise, download Python from [python.org/downloads](https://www.python.org/downloads/) and run the installer.
**On the first screen, tick ✅ "Add python.exe to PATH"** before clicking *Install Now*.

### 2. Download tora

**With Git:**

```bat
cd %USERPROFILE%
git clone https://github.com/DDDaniel18/tora-cli.git
```

**Without Git:** click the green **Code** button at the top of this page → **Download ZIP**, and extract it to a folder you'll keep, for example `C:\Users\<you>\tora-cli`. If the extracted folder is called `tora-cli-main`, you can rename it to `tora-cli`.

### 3. Install the one dependency

```bat
cd %USERPROFILE%\tora-cli
pip install -r requirements.txt
```

This installs [pyluach](https://github.com/simlist/pyluach), which works out the Hebrew date and the weekly parasha.

### 4. Make `tora` work from anywhere

Windows finds commands by looking in the folders listed in the `PATH` setting. Add the tora-cli folder to it:

1. Press <kbd>Win</kbd>, type **environment variables**, and open **"Edit environment variables for your account"**.
2. In the top list, select **Path** and click **Edit…**
3. Click **New** and paste the folder's full path, for example `C:\Users\<you>\tora-cli`.
4. Click **OK** on every window.

<details>
<summary>Or do it with one command</summary>

Run this in **PowerShell** from inside the tora folder. It adds the folder to your user PATH only:

```powershell
[Environment]::SetEnvironmentVariable("Path", [Environment]::GetEnvironmentVariable("Path","User") + ";$PWD", "User")
```

</details>

### 5. Try it

**Close the terminal and open a new one** (the PATH change only reaches new windows), then type:

```bat
tora
```

### 🛠️ Troubleshooting

| Problem | Fix |
|---|---|
| `'tora' is not recognized…` | Open a **new** terminal. Run `where tora` to check that Windows finds it; if not, recheck step 4. |
| `'python' is not recognized…` | Reinstall Python with **"Add python.exe to PATH"** ticked (step 1). |
| `ModuleNotFoundError: pyluach` | Run step 3 again. |
| Hebrew shows as boxes `□□□` | Your terminal font has no Hebrew letters. In **Windows Terminal** → Settings → your profile → Appearance → Font face, set `Cascadia Mono, Noto Sans Hebrew` (install [Noto Sans Hebrew](https://fonts.google.com/noto/specimen/Noto+Sans+Hebrew) first). |
| Strange symbols like `←[38;2…` | You're in the old console window. Use [Windows Terminal](https://aka.ms/terminal), or run `tora -p` for plain text. |

### Removing it

Delete the tora-cli folder and remove it from **Path** (step 4). Optionally run `pip uninstall pyluach`.

## 🧭 Usage

```text
tora            a random dvar Torah
tora -s         a short one
tora -l         a long one (stories from the Gemara and Midrash)
tora -w         one on this week's parasha
tora -t         summary of this week's parasha and today's special day
tora -p         plain text, no frame or colors
tora /?         help  (also -h, -?, ?)
```

Colors switch off automatically when the output is piped or `NO_COLOR` is set.

## 📚 Where the content comes from

| File | What's in it |
|---|---|
| `tora.txt` | Short sayings: Pirkei Avot, Talmud, Rashi, Midrash, Likutei Moharan |
| `tora-long.txt` | Longer stories, in the original wording (Aramaic kept as is) |
| `tora-parasha.txt` | One hand-picked dvar Torah for each of the 54 parashot |
| `tora-parasha-sources.json` | More sources per parasha, from Sefaria's curated lists, verbatim |
| `tora-summaries.json` | Sefaria's Hebrew summaries of every parasha and special day |

A few entries are well-known stories without a written source (Rabbi Zusha, Rabbi Yisrael Salanter and others). They are labeled as stories or attributed sayings.

### Checking the sources

```bat
python dev\verify.py
```

`verify.py` fetches the original Hebrew of each cited source from Sefaria and reports how closely each entry matches it. Add entries, add their reference to `dev/refs.json`, and run it again. To refresh the Sefaria data, run `dev\build_summaries.py` and `dev\build_parasha_sources.py`.

## 🙏 Credits

- Texts and summaries: [Sefaria](https://www.sefaria.org), the free library of Jewish texts. Each text is under the license Sefaria lists for it.
- Hebrew calendar and parasha: [pyluach](https://github.com/simlist/pyluach).

## 📄 License

The code is under the [MIT License](LICENSE). Texts taken from Sefaria remain under their own licenses.
