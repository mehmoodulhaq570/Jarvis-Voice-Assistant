"""Text to speech and speech to text."""
import datetime

import pyttsx3
import speech_recognition as sr

_engine = None


def _get_engine():
    global _engine
    if _engine is None:
        _engine = pyttsx3.init("sapi5")
        voices = _engine.getProperty("voices")
        _engine.setProperty("voice", voices[0].id)
    return _engine


def speak(text):
    engine = _get_engine()
    engine.say(text)
    engine.runAndWait()


def say(text):
    """Print and speak the same text."""
    print(text)
    speak(text)


def wish_me():
    hour = datetime.datetime.now().hour
    if hour < 12:
        say("Good Morning!")
    elif hour < 18:
        say("Good Afternoon!")
    else:
        say("Good Evening!")
    say("I am Jarvis Sir. Please tell me how may I help you")


def take_command():
    """Listen on the microphone. Returns the text, or "None" if not understood."""
    recognizer = sr.Recognizer()
    recognizer.energy_threshold = 5000
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language="en-in")
        print(f"User said: {query}\n")
    except Exception:
        print("Say that again please...")
        return "None"
    return query
