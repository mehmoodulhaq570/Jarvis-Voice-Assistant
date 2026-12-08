# Jarvis Voice Assistant

A voice assistant for Windows, written in Python. It listens through the microphone, understands a set of spoken commands and answers by voice. This was a first-semester final project.

## What it can do

- Search Wikipedia and read the summary aloud
- Open websites (YouTube, Google, Stack Overflow, WhatsApp Web, weather)
- Search Google or YouTube by voice
- Open programs (Chrome, VS Code, IDLE, Word, Excel, PowerPoint)
- Play music from a folder
- Tell the time
- Send an email
- GUI version only: password check, digital clock, analogue clock, timer

## Requirements

- Windows (it uses the SAPI5 voice engine)
- Python 3.10 or newer
- A microphone and an internet connection

## Setup

```
pip install -r requirements.txt
copy .env.example .env
```

Edit `.env` and fill in your own values. The `.env` file is ignored by git.

If `PyAudio` fails to install, download a matching wheel for your Python version and install it with `pip install <file>.whl`.

## Run

```
cd src
python -m jarvis          # voice only
python -m jarvis --gui    # start window with password
```

Say "quit" to stop the voice-only version.

## Settings

All settings are environment variables, or lines in `.env`.

| Name | Meaning |
|---|---|
| `JARVIS_PASSWORD` | Password for the GUI version |
| `JARVIS_EMAIL` | Gmail address to send from |
| `JARVIS_EMAIL_PASSWORD` | Gmail app password |
| `JARVIS_EMAIL_TO` | Who "email to kashif" sends to |
| `JARVIS_MUSIC_DIR` | Folder for "play music" (default: your Music folder) |
| `JARVIS_WEATHER_URL` | Page for "tell about today weather" |

Program paths and website links are in `src/jarvis/config.py`. Edit them for your machine.

## Layout

```
src/jarvis/
  speech.py     speak and listen
  commands.py   what each spoken command does
  config.py     settings and program paths
  auth.py       password check
  gui.py        start window, clocks, timer
  main.py       voice loop
docs/           project report (PDF and DOCX)
archive/        early scripts from the semester, for reference only
```

## Security note

Early versions of this project had an email address and password written in the code. Those values are still in the old git history. Anyone who used them should change that password.
