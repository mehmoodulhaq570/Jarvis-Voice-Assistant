"""Voice commands shared by the voice-only and GUI versions."""
import datetime
import os
import smtplib
import webbrowser
from urllib.parse import quote_plus

import speech_recognition as sr
import wikipedia

from . import config
from .speech import say, speak, take_command

GOOGLE_SEARCH = "https://www.google.com/search?q="
YOUTUBE_SEARCH = "https://www.youtube.com/results?search_query="


def send_email(to, content):
    if not (config.EMAIL_ADDRESS and config.EMAIL_PASSWORD):
        raise RuntimeError("Set JARVIS_EMAIL and JARVIS_EMAIL_PASSWORD first.")
    server = smtplib.SMTP("smtp.gmail.com", 587)
    try:
        server.ehlo()
        server.starttls()
        server.login(config.EMAIL_ADDRESS, config.EMAIL_PASSWORD)
        server.sendmail(config.EMAIL_ADDRESS, to, content)
    finally:
        server.close()


def listen_and_search(base_url):
    """Listen for one phrase and open `base_url` + phrase in the browser."""
    recognizer = sr.Recognizer()
    recognizer.energy_threshold = 5000
    with sr.Microphone() as source:
        print("Speak the words you want to search:")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        webbrowser.open(base_url + quote_plus(text))
    except Exception:
        print("Can't recognize")


def _wikipedia(query):
    speak("Searching Wikipedia...")
    topic = query.replace("wikipedia", "").strip()
    try:
        results = wikipedia.summary(topic, sentences=2)
    except Exception as e:
        print(e)
        speak("Sorry, I could not find that on Wikipedia")
        return
    speak("According to Wikipedia")
    print(results)
    speak(results)


def _play_music():
    songs = sorted(os.listdir(config.MUSIC_DIR))
    print(songs)
    if songs:
        os.startfile(os.path.join(config.MUSIC_DIR, songs[0]))


def _tell_time():
    now = datetime.datetime.now().strftime("%H:%M:%S")
    print(now)
    speak(f"Sir, The time is {now}")


def _email():
    try:
        speak("What should I say?")
        content = take_command()
        send_email(config.EMAIL_RECIPIENT, content)
        speak("Email has been sent!")
    except Exception as e:
        print(e)
        speak("Sorry, I am not able to send this email")


def _quit():
    raise SystemExit


def handle(query, extras=None):
    """Run the first command found in `query`.

    `extras` maps a phrase to a function and is checked first. The GUI version
    uses it for its clocks and timer. Returns True if a command ran.
    """
    for phrase, action in (extras or {}).items():
        if phrase in query:
            action()
            return True

    if "wikipedia" in query:
        _wikipedia(query)
        return True

    for phrase, url in config.SITES.items():
        if phrase in query:
            webbrowser.open(url)
            return True

    simple = (
        ("search from google", lambda: listen_and_search(GOOGLE_SEARCH)),
        ("search from youtube", lambda: listen_and_search(YOUTUBE_SEARCH)),
        ("play music", _play_music),
        ("the time", _tell_time),
        ("email to kashif", _email),
        ("quit", _quit),
    )
    for phrase, action in simple:
        if phrase in query:
            action()
            return True

    for phrase, path in config.APPS.items():
        if phrase in query:
            os.startfile(path)
            return True

    return False
