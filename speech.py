"""Bonus: Speech Recognition e Text-to-Speech."""

import pyttsx3

tts = pyttsx3.init()
tts.setProperty('rate', 150)

# Voce femminile inglese (Karen - Australia)
for voice in tts.getProperty('voices'):
    if 'karen' in voice.id.lower():
        tts.setProperty('voice', voice.id)
        break

# Speech Recognition (opzionale)
try:
    import speech_recognition as sr
    recognizer = sr.Recognizer()
    SR_AVAILABLE = True
except ImportError:
    SR_AVAILABLE = False
    recognizer = None


def parla(testo):
    tts.say(testo)
    tts.runAndWait()


def ascolta():
    if not SR_AVAILABLE:
        return input("👤 Type: ")
    try:
        with sr.Microphone() as source:
            print("🎤 Listening... (speak now)")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
        testo = recognizer.recognize_google(audio, language="en-US")
        print(f"👤 You said: {testo}")
        return testo
    except (AttributeError, sr.WaitTimeoutError, sr.UnknownValueError, sr.RequestError) as e:
        print(f"❌ {type(e).__name__}")
        return input("👤 Type instead: ")
