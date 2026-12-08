"""Settings read from environment variables (or a .env file).

Nothing secret is stored in the source code.
"""
import os
from pathlib import Path


def _load_dotenv():
    """Load KEY=VALUE lines from a .env file in the current folder, if any."""
    env_file = Path(".env")
    if not env_file.is_file():
        return
    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


_load_dotenv()

EMAIL_ADDRESS = os.environ.get("JARVIS_EMAIL", "")
EMAIL_PASSWORD = os.environ.get("JARVIS_EMAIL_PASSWORD", "")
EMAIL_RECIPIENT = os.environ.get("JARVIS_EMAIL_TO", "")
ACCESS_PASSWORD = os.environ.get("JARVIS_PASSWORD", "")
MUSIC_DIR = os.environ.get("JARVIS_MUSIC_DIR", str(Path.home() / "Music"))
WEATHER_URL = os.environ.get("JARVIS_WEATHER_URL", "https://weather.com/")

LOCALAPPDATA = os.environ.get("LOCALAPPDATA", "")

# Programs that "open <name>" can start. Edit for your machine.
APPS = {
    "open chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "open code": os.path.join(LOCALAPPDATA, r"Programs\Microsoft VS Code\Code.exe"),
    "open python": os.path.join(
        LOCALAPPDATA, r"Programs\Python\Python310\Lib\idlelib\idle.pyw"
    ),
    "open powerpoint": r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE",
    "open word": r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
    "open world": r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
    "open excel": r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
}

# Websites that "open <name>" can show.
SITES = {
    "open youtube": "https://www.youtube.com",
    "open google": "https://www.google.com",
    "open stackoverflow": "https://stackoverflow.com",
    "open stack overflow": "https://stackoverflow.com",
    "open whatsapp": "https://web.whatsapp.com/",
    "tell about today weather": WEATHER_URL,
}
