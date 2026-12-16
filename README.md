# Project Jarvis

A voice assistant built in Python that wakes up when you say its name, opens websites, plays your saved songs, and answers questions out loud. It uses free tools only: no paid APIs, no API keys, no accounts.

> Say **"Jarvis"** and it replies **"Yes sir"**. Then tell it what to do.

## Features

- **Wake word:** listens continuously and wakes up on "Jarvis".
- **Open websites:** YouTube, Google, GitHub, Gmail and more, by voice.
- **Play your songs:** keeps a personal song list in a separate file. If a song isn't in the list, it searches YouTube instead.
- **Answers questions:** reads a short Wikipedia summary aloud for "who is / what is" questions, and falls back to a Google search when Wikipedia has nothing.
- **Time and date:** tells you the current time and date.
- **Error feedback:** prints an error when it hears something that isn't the wake word.
- **Completely free:** no OpenAI, no News API, no keys.

## Requirements

- Python 3.8 or newer
- A working microphone and speakers
- An internet connection (speech recognition uses Google's free web service)

Python packages:

| Package | Purpose |
|---|---|
| `SpeechRecognition` | Converts your voice to text |
| `pyttsx3` | Offline text-to-speech |
| `pyaudio` | Microphone access |
| `wikipedia` | Short answers for questions |

`webbrowser`, `difflib` and `datetime` are part of Python and need no installation.

## Installation

1. **Clone or download** this project and open the folder in a terminal.

2. **Create and activate a virtual environment:**

   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install the dependencies:**

   ```bash
   pip install SpeechRecognition pyttsx3 pyaudio wikipedia
   ```

   **If `pyaudio` fails to install:**

   - Windows: `pip install pipwin`, then `pipwin install pyaudio`
   - Linux: `sudo apt install portaudio19-dev`, then retry the pip install
   - macOS: `brew install portaudio`, then retry the pip install

## Project structure

```
jarvis/
├── main.py            # the assistant itself
├── musicLibrary.py    # your saved songs (name -> link)
└── README.md
```

Both Python files must be in the same folder.

## Usage

Run it from inside the activated virtual environment:

```bash
python main.py
```

Stay quiet for a second while it calibrates to your room, then say **"Jarvis"**. After it answers "Yes sir", say your command.

### Example commands

| You say | Jarvis does |
|---|---|
| "Jarvis" ... "open youtube" | Opens YouTube |
| "Jarvis" ... "play skyfall" | Opens the saved link for Skyfall |
| "Jarvis" ... "play some other song" | Searches it on YouTube |
| "Jarvis" ... "who is APJ Abdul Kalam" | Reads a two-sentence Wikipedia summary |
| "Jarvis" ... "search best laptops" | Opens a Google search |
| "Jarvis" ... "what time is it" | Speaks the current time |
| "Jarvis" ... "news" | Opens Google News |
| "Jarvis" ... "exit" | Says goodbye and stops |

## Customizing

### Add songs

Open `musicLibrary.py` and add a line in the same format: lowercase name, a colon, the link, and a comma after every line except the last.

```python
music = {
    "skyfall": "https://www.youtube.com/watch?v=DeumyOzKqgI",
    "lover boy": "https://www.youtube.com/watch?v=AX6fiTtQqRI",
    "your new song": "https://www.youtube.com/watch?v=XXXXXXXXXXX"
}
```

Use full, distinctive song names. Very short names can be matched by accident when you say other words.

### Add websites

In `main.py`, add a line to the `SITES` dictionary:

```python
SITES = {
    "google": "https://www.google.com",
    "stackoverflow": "https://stackoverflow.com",
}
```

### Make Jarvis say "Error" out loud

Near the top of `main.py`, change:

```python
SPEAK_ERRORS = True
```

## How it works

1. `listen()` records from the microphone and sends the audio to Google's free speech service, which returns text.
2. The main loop checks whether the text contains the wake word "jarvis".
3. If it does, Jarvis says "Yes sir" and listens once more for a command.
4. `process_command()` decides what to do: open a site, play a song, search Google, tell the time, or answer a question.
5. Song names are matched with `difflib`, so small mishearings (for example "sky fall" for "skyfall") still find the right song.
6. Questions are answered from Wikipedia. If no page is found, Jarvis opens a Google search.

## Troubleshooting

| Problem | What to try |
|---|---|
| Jarvis never speaks | Test `pyttsx3` alone (`init`, `say`, `runAndWait`). Check your system volume and output device. |
| It never hears me | Run `print(sr.Microphone.list_microphone_names())`. If your mic isn't listed, reinstall `pyaudio`. With several mics, pass `device_index=N` to `sr.Microphone`. |
| Recognition error | `recognize_google` needs internet. Check your connection. |
| `ModuleNotFoundError` | The virtual environment isn't activated, or the packages were installed outside it. |
| `musicLibrary` not found | Keep `main.py` and `musicLibrary.py` in the same folder and run Python from that folder. |

## Limitations

- Speech recognition needs internet and relies on Google's free service, which has unofficial usage limits. This is fine for personal use.
- Jarvis cannot read Google's answer box aloud, because that would need scraping or a paid API. Wikipedia covers factual questions, and everything else opens Google.
- Wake word detection works by transcribing short audio clips, so it is simple but slightly slow.
- Wikipedia answers work for facts about people, places and things, not for news, weather or opinions.

## Code Documentation

- I have created a separate PDF explaining the complete
code of Project Jarvis, including how each part works.
[Click here to read the complete code explanation](PROJECT%20JARVIS%20-%20CODE%20EXPLAINATION.pdf)

## Roadmap

- [ ] Open desktop apps (Notepad, Chrome) with `os.startfile` or `subprocess`
- [ ] Add songs by voice by writing to `musicLibrary.py`
- [ ] Jokes with the free `pyjokes` package
- [ ] Volume control on Windows with `pycaw`
- [ ] Fully offline recognition with Vosk or Whisper
- [ ] A dedicated wake-word engine such as openWakeWord

## Author

Built by **Shubham Sadatiya** as a learning project.
