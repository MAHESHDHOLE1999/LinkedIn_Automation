# LinkedIn AI Auto Job Applier 🤖

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](https://www.python.org/downloads/)
[![Discord](https://img.shields.io/badge/Discord-join-5865F2.svg)](https://discord.gg/fFp7uUzWCY)
[![Sponsor](https://img.shields.io/badge/Sponsor-GodsScion-EA4AAA.svg)](https://github.com/sponsors/GodsScion)

A free, open-source tool that automates job applications on LinkedIn. It runs entirely on
your own computer, using your own LinkedIn account. It finds jobs relevant to you, fills in
the application questions — optionally with AI help — and applies using the resume you
provide. Can apply to 100+ jobs in under an hour.

Nothing is uploaded anywhere: your details stay in local files, and the control panel is
reachable only from your own machine.

## 📽️ See it in Action

[![Auto Job Applier demo video](https://github.com/GodsScion/Auto_job_applier_linkedIn/assets/100998531/429f7753-ebb0-499b-bc5e-5b4ee28c4f69)](https://youtu.be/gMbB1fWZDHw)

Click the image above to watch the demo, or use this link: https://youtu.be/gMbB1fWZDHw

## 🚀 Setup and run

Follow these steps in order. You only need to do steps 1 to 3 once.

### Step 1: Install Python

1. Go to https://www.python.org/downloads/ and download Python (version 3.10 or newer).
2. Open the installer.
3. **Windows only:** tick the box **"Add Python to PATH"** at the bottom of the first screen.
4. Click **Install Now** and wait for it to finish.

### Step 2: Install Google Chrome

Download and install Chrome from https://www.google.com/chrome. If you already have it,
skip this step.

### Step 3: Download this project

1. At the top of this GitHub page, click the green **Code** button.
2. Click **Download ZIP**.
3. Unzip the file into a folder you can find again, such as your Desktop.

### Step 4: Start the tool

Open the project folder and double-click the file for your computer:

| Your computer | File to double-click |
|---|---|
| Windows | `start.bat` |
| Mac | `start.command` |
| Linux | `start.sh` |

A black window opens. **The first time, it installs everything it needs, which takes a
minute or two.** Leave this window open the whole time you use the tool.

### Step 5: Fill in your details

Your web browser opens a page called the **control panel**. If it doesn't open by itself,
copy the address shown in the black window (for example `http://127.0.0.1:5000`) into
your browser.

Go through each tab and fill it in:

1. **Account:** your LinkedIn email and password (optional: leave them blank to log in yourself in Chrome).
2. **Profile:** your name, phone number, address and where your resume file is.
3. **Search:** the job titles you want, for example `Python Developer`.
4. **Filters:** location, experience level, remote or on-site, and so on.
5. **Run settings:** how the tool behaves while it runs.

Click **Save** when you're done.

### Step 6: Do a test run first

Before applying for real, turn on test mode so the tool fills in applications **without
sending them**:

1. Open the `config` folder and open `settings.py` in a text editor such as Notepad.
2. Find the line `stop_before_submit = False`.
3. Change `False` to `True` and save the file.

Now follow Step 7 and watch what the tool writes. When you're happy with it, change
`True` back to `False` to apply for real.

### Step 7: Start applying

1. In the control panel, open the **Run** tab.
2. Click **Start**.
3. A Chrome window opens and starts applying to jobs. Keep it on screen and don't use
   it while the tool is working.
4. Click **Stop** whenever you want to stop.

**Next time,** just repeat Step 4 and Step 7. Your details are saved.

### Good to know

- **It stops on its own after 25 applications per run and 40 per day.** This helps keep
  your LinkedIn account safe. You can change these numbers in the **Run settings** tab.
- **If LinkedIn asks you to prove you're human** (a security check or CAPTCHA), the tool
  stops and waits for you. Solve it yourself in the Chrome window.
- **Your details stay on your computer.** Nothing is uploaded anywhere.

### Something not working?

| Problem | What to do |
|---|---|
| "Python was not found" | Install Python again and make sure you tick **"Add Python to PATH"** (Step 1) |
| The black window closes straight away | Delete the `.venv` folder in the project folder, then try Step 4 again |
| Chrome shows an error | Update Chrome to the latest version, then try again |
| The control panel page won't open | Copy the exact address shown in the black window into your browser |

Still stuck? Watch the [setup video](https://youtu.be/f9rdz74e1lM) or ask on
[Discord](https://discord.gg/fFp7uUzWCY).

### For advanced users: run from the terminal

If you'd rather use commands than the launcher:

```bash
# 1. Create a virtual environment (optional, but recommended)
python -m venv .venv
.venv\Scripts\Activate.ps1        # Windows (PowerShell)
source .venv/bin/activate         # Mac / Linux

# 2. Install the packages
pip install -r requirements.txt

# 3. Run it
python app.py                     # the control panel
python runAiBot.py                # or run the bot directly, without the panel
```

You can also set everything by editing the files in the `config/` folder instead of using
the control panel. See [Installation](docs/install.md) and
[Configuration](docs/configuration.md).

To run the tests: `pip install -r requirements-dev.txt`, then `python -m pytest`.

## 📚 Documentation

Full documentation lives in **[`docs/`](docs/README.md)**.

| | |
|---|---|
| [Installation](docs/install.md) | Python, Chrome, packages, the Chrome driver, running the bot and the control panel |
| [Configuration](docs/configuration.md) | How configuration works and the order to do it in |
| → [`personals.py`](docs/config-personals.md) | Your name, phone, address, equal-opportunity answers |
| → [`questions.py`](docs/config-questions.md) | Easy Apply answers: experience, work authorization, salary, notice period, resume |
| → [`search.py`](docs/config-search.md) | Search terms, LinkedIn filters, skip rules, visa-sponsorship filtering |
| → [`secrets.py`](docs/config-secrets.md) | LinkedIn login and the optional AI setup |
| → [`settings.py`](docs/config-settings.md) | How the bot runs: click gap, background mode, safe mode, dry runs |
| [Contributing](CONTRIBUTING.md) | Code guidelines, where to send PRs, running the tests |
| [Support and community](docs/support.md) | Discord, GitHub Discussions, socials, sponsoring |
| [Disclaimer, Terms and License](docs/legal.md) | Read this before you use the tool |

Version history and release notes are on the
[Releases page](https://github.com/GodsScion/Auto_job_applier_linkedIn/releases).

## 🙌 Community and socials

- **Discord server**: https://discord.gg/fFp7uUzWCY — the fastest place to get help
- **GitHub Discussions**: https://github.com/GodsScion/Auto_job_applier_linkedIn/discussions
- **LinkedIn**: https://www.linkedin.com/in/saivigneshgolla/
- **X/Twitter**: https://x.com/saivigneshgolla
- **Email**: saivigneshgolla@outlook.com

If this tool helped you, please share it with your peers, or
[sponsor the project](https://github.com/sponsors/GodsScion). It is built by one independent
developer.

## 📜 Disclaimer

**This tool runs on your own computer and acts through your own accounts. It is provided
free and open source, with no warranty of any kind. You are responsible for how you use it,
including making sure your use complies with the terms of any website or service you use it
with.** See [Disclaimer, Terms and Conditions](docs/legal.md).

## ⚖️ License

Copyright (c) 2024-2026 Sai Vignesh Golla. Licensed under the **MIT License** — see
[`LICENSE`](LICENSE). Releases before August 2026 were AGPL-3.0; see [`NOTICE`](NOTICE) for
the relicensing history.
