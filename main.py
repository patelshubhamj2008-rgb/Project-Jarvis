import difflib
import datetime
import webbrowser
import speech_recognition as sr
import pyttsx3
import wikipedia
import musicLibrary

SPEAK_ERRORS = False   # True = Jarvis also says "error" out loud

SITES = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "facebook": "https://www.facebook.com",
    "linkedin": "https://www.linkedin.com",
    "instagram": "https://www.instagram.com",
    "github": "https://www.github.com",
    "gmail": "https://mail.google.com",
}

recognizer = sr.Recognizer()
recognizer.dynamic_energy_threshold = True


def speak(text):
    print("Jarvis:", text)
    try:
        engine = pyttsx3.init()      # fresh engine every time avoids the "goes silent" bug
        engine.setProperty("rate", 175)
        engine.say(text)
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        print("Speech error:", e)


def error(msg):
    print("Error:", msg)
    if SPEAK_ERRORS:
        speak("Error")


def listen(timeout=None, phrase_limit=None):
    """Returns recognized text in lowercase, or '' on failure."""
    with sr.Microphone() as source:
        print("Listening...")
        try:
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_limit)
        except sr.WaitTimeoutError:
            return ""
    try:
        text = recognizer.recognize_google(audio)   # free, no key
        print("You said:", text)
        return text.lower().strip()
    except sr.UnknownValueError:
        error("Could not understand audio")
        return ""
    except sr.RequestError as e:
        error(f"Internet/recognition problem: {e}")
        return ""


def play_song(name):
    songs = musicLibrary.music
    match = difflib.get_close_matches(name, songs.keys(), n=1, cutoff=0.5)
    if match:
        speak(f"Playing {match[0]}")
        webbrowser.open(songs[match[0]])
    else:
        speak("That song is not in your library, searching on YouTube.")
        webbrowser.open("https://www.youtube.com/results?search_query=" + name.replace(" ", "+"))


def answer_question(query):
    try:
        wikipedia.set_lang("en")
        result = wikipedia.summary(query, sentences=2, auto_suggest=True)
        speak(result)
    except Exception:
        speak("I could not find a direct answer, opening Google.")
        webbrowser.open("https://www.google.com/search?q=" + query.replace(" ", "+"))


def process_command(c):
    if not c:
        return True

    if c.startswith("open "):
        site = c[5:].strip()
        if site in SITES:
            speak(f"Opening {site}")
            webbrowser.open(SITES[site])
        else:
            speak(f"Opening {site}")
            webbrowser.open(f"https://www.{site.replace(' ', '')}.com")

    elif c.startswith("play "):
        play_song(c[5:].strip())

    elif c.startswith("search "):
        q = c[7:].strip()
        speak(f"Searching {q}")
        webbrowser.open("https://www.google.com/search?q=" + q.replace(" ", "+"))

    elif "news" in c:
        speak("Opening Google News")
        webbrowser.open("https://news.google.com")

    elif "time" in c:
        speak("It is " + datetime.datetime.now().strftime("%I:%M %p"))

    elif "date" in c or "today" in c:
        speak("Today is " + datetime.datetime.now().strftime("%A, %d %B %Y"))

    elif c in ("exit", "quit", "stop", "goodbye", "shut down"):
        speak("Goodbye sir.")
        return False

    else:
        for prefix in ("who is", "what is", "tell me about", "who was", "what are"):
            if c.startswith(prefix):
                c = c[len(prefix):].strip()
                break
        answer_question(c)

    return True


if __name__ == "__main__":
    with sr.Microphone() as source:
        print("Calibrating microphone, stay quiet for a second...")
        recognizer.adjust_for_ambient_noise(source, duration=1)

    speak("Initializing Jarvis")

    running = True
    while running:
        print("\nSay 'Jarvis' to wake me up...")
        heard = listen(timeout=5, phrase_limit=3)

        if not heard:
            continue

        if "jarvis" in heard:
            speak("Yes sir")
            command = listen(timeout=7, phrase_limit=8)
            if command:
                running = process_command(command)
            else:
                error("No command heard")
        else:
            error(f"'{heard}' is not the wake word")