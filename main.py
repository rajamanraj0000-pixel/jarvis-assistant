import os
import speech_recognition as sr
import pyttsx3
import webbrowser
import requests
from openai import OpenAI
from gtts import gTTS
from dotenv import load_dotenv
import pygame
import subprocess

# Load .env file
load_dotenv()

NEWSDATA_API_KEY = os.getenv("NEWSDATA_API_KEY", "")


try:
    import musicLibrary
    MUSIC_LIBRARY_AVAILABLE = True
except ImportError:
    MUSIC_LIBRARY_AVAILABLE = False
    print("Warning: musicLibrary module not found. Play commands will be disabled.")

recognizer = sr.Recognizer()
engine = pyttsx3.init()

ollamaClient = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama" 
)

OLLAMA_MODEL = "llama3.2" 


# ====================== NEW APP OPEN MAP ======================
APP_OPEN_MAP = {
    "camera":       "start microsoft.windows.camera:",
    "calculator":   "calc",
    "whatsapp":     "start whatsapp:",
    "vscode":       "code",
    "vs code":      "code",
    "chatgpt":      "https://chatgpt.com",
    "fileexplorer": "explorer",
    "files":        "explorer",
    "explorer":     "explorer",
    "word":         "start winword",
    "powerpoint":   "start powerpnt",
    "excel":        "start excel",
    "notepad":      "notepad",
}


# TEXT TO SPEECH
def speak(text):
    """Convert text to speech using gTTS and play via pygame."""
    print(f"Jarvis: {text}")
    try:
        tts = gTTS(text)
        tts.save("temp.mp3")

        pygame.mixer.init()
        pygame.mixer.music.load("temp.mp3")
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

        pygame.mixer.music.unload()
        os.remove("temp.mp3")

    except Exception as e:
        print(f"[speak] gTTS failed: {e} — using fallback")
        engine.say(text)
        engine.runAndWait()


# CLOSE APPLICATION  ← Added Word, PowerPoint, Excel, VS Code, WhatsApp, Calculator
APP_PROCESS_MAP = {
    # ── Browsers ──
    "chrome":       "chrome.exe",
    "firefox":      "firefox.exe",
    "edge":         "msedge.exe",
    # ── Office apps ──
    "word":         "WINWORD.EXE",
    "powerpoint":   "POWERPNT.EXE",
    "excel":        "EXCEL.EXE",
    # ── Dev tools ──
    "vs code":      "Code.exe",
    "vscode":       "Code.exe",
    # ── Communication ──
    "whatsapp":     "WhatsApp.exe",
    # ── System / Media ──
    "notepad":      "notepad.exe",
    "vlc":          "vlc.exe",
    "spotify":      "Spotify.exe",
    "calculator":   "CalculatorApp.exe",
    # ── Web apps running in Chrome ──
    "youtube":      "chrome.exe",
    "google":       "chrome.exe",
    "facebook":     "chrome.exe",
    "twitter":      "chrome.exe",
    "instagram":    "chrome.exe",
    "linkedin":     "chrome.exe",
    "github":       "chrome.exe",
}

def closeApplication(app_name):
    """Close an application by name."""
    app_name_lower = app_name.lower()
    process = None

    for keyword, proc in APP_PROCESS_MAP.items():
        if keyword in app_name_lower:
            process = proc
            break

    if process:
        try:
            subprocess.run(["taskkill", "/IM", process, "/F"], check=False)
            print(f"[closeApplication] Closed: {process}")
        except Exception as e:
            print(f"[closeApplication] Error: {e}")
    else:
        speak(f"Sorry, I don't know how to close {app_name}.")


# WEBSITES (Your original dictionary - unchanged)
WEBSITES = {
    "youtube":   "https://www.youtube.com",
    "google":    "https://www.google.com",
    "facebook":  "https://www.facebook.com",
    "twitter":   "https://www.twitter.com",
    "instagram": "https://www.instagram.com",
    "github":    "https://www.github.com",
    "linkedin":  "https://www.linkedin.com",
    "reddit":    "https://www.reddit.com",
    "wikipedia": "https://www.wikipedia.org",
}


# AI PROCESSING (Your original function - unchanged)
def aiProcess(command):
    """Send command to local Ollama model and return response."""
    try:
        print(f"[Ollama] Thinking about: {command}")

        completion = ollamaClient.chat.completions.create(
            model=OLLAMA_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a virtual assistant named Jarvis. "
                        "Give short, helpful, and friendly responses. "
                        "Keep answers under 3 sentences."
                    )
                },
                {
                    "role": "user",
                    "content": command
                }
            ]
        )
        response = completion.choices[0].message.content
        print(f"[Ollama] Response: {response}")
        return response

    except Exception as e:
        print(f"[aiProcess] Error: {e}")
        return (
            "Sorry, I couldn't process that. "
            "Make sure Ollama is running with: ollama serve"
        )


# FETCH NEWS (Your original function - unchanged)
def fetchNews(topic="technology"):
    """Fetch and read out top 5 news headlines."""
    if not NEWSDATA_API_KEY:
        speak("News API key is not set. Please add NEWSDATA_API_KEY to your .env file.")
        return

    try:
        url = f"https://newsdata.io/api/1/news?apikey={NEWSDATA_API_KEY}&q={topic}&language=en"
        r = requests.get(url, timeout=10)

        if r.status_code == 200:
            data = r.json()
            articles = data.get("results", [])

            if not articles:
                speak("Sorry, I couldn't find any news right now.")
                return

            speak(f"Here are the top {min(5, len(articles))} {topic} headlines.")
            for article in articles[:5]:
                title = article.get("title", "No title available")
                speak(title)
        else:
            speak(f"Failed to fetch news. Status code: {r.status_code}")

    except requests.exceptions.Timeout:
        speak("The news request timed out. Please try again.")
    except Exception as e:
        print(f"[fetchNews] Error: {e}")
        speak("Sorry, I couldn't fetch the news right now.")


# PLAY MUSIC (Your original function - unchanged)
def playMusic(command):
    """Play a song from the music library."""
    
    if not MUSIC_LIBRARY_AVAILABLE:
        speak("Music library is not available.")
        return

    parts = command.lower().split("play", 1)

    if len(parts) < 2 or not parts[1].strip():
        speak("Please tell me which song to play.")
        return

    song_query = parts[1].strip().lower()

    for song_name, url in musicLibrary.music.items():
        if song_query in song_name.lower():
            speak(f"Playing {song_name}")
            webbrowser.open(url)
            return

    speak(f"Sorry, I couldn't find {song_query} in your music library.")


# Open Application Function (unchanged)
def openApplication(app_name):
    """Open common Windows applications."""
    app_lower = app_name.lower().strip()
    
    for keyword, cmd in APP_OPEN_MAP.items():
        if keyword in app_lower:
            try:
                speak(f"Opening {app_name}")
                if cmd.startswith("http"):
                    webbrowser.open(cmd)
                else:
                    subprocess.run(cmd, shell=True, check=False)
                return True
            except Exception as e:
                print(f"[openApplication] Error: {e}")
                speak(f"Failed to open {app_name}.")
                return True
    return False


# Shutdown Laptop  ← IMPROVED: catches more phrases, no need for "laptop/pc/computer"
def shutdown_laptop():
    """Shutdown the laptop."""
    speak("Shutting down your laptop in 10 seconds. Goodbye boss!")
    try:
        subprocess.run(["shutdown", "/s", "/t", "10"], check=False)
    except Exception as e:
        print(f"[shutdown] Error: {e}")
        speak("Sorry, I could not initiate shutdown.")


# PROCESS COMMAND
def processCommand(c):
    """Parse and execute voice commands."""
    c_lower = c.lower().strip()
    print(f"[Command] {c_lower}")

    # 1. Shutdown feature  ← IMPROVED: works with many phrases
    if any(phrase in c_lower for phrase in [
        "shutdown", "shut down",
        "shutdown my laptop", "shut down my laptop",
        "shutdown my computer", "shut down my computer",
        "shutdown my pc", "shut down my pc",
        "turn off my laptop", "turn off my computer", "turn off my pc"
    ]):
        shutdown_laptop()
        return

    # 2. Say / Repeat feature
    if c_lower.startswith("say ") or c_lower.startswith("repeat "):
        text_to_say = c.replace("say ", "", 1).replace("repeat ", "", 1).strip()
        if text_to_say:
            speak(text_to_say)
        else:
            speak("What would you like me to say?")
        return

    # 3. Go to sleep / Quit feature
    if any(phrase in c_lower for phrase in ["go to sleep", "stop listening", "quit listening", "sleep now"]):
        speak("Going to sleep. Say Jarvis to wake me up again.")
        return

    # 4. Open applications (local apps + original websites)
    if c_lower.startswith("open "):
        app_name = c_lower.replace("open ", "", 1).strip()
        
        if openApplication(app_name):
            return
        
        if app_name in WEBSITES:
            speak(f"Opening {app_name}")
            webbrowser.open(WEBSITES[app_name])
        else:
            speak(f"Searching for {app_name}")
            webbrowser.open(f"https://www.google.com/search?q={app_name}")
        return

    # 5. Close applications  ← NOW supports word, powerpoint, excel, vscode, whatsapp, calculator
    if c_lower.startswith("close "):
        app_name = c_lower.replace("close ", "", 1).strip()
        speak(f"Closing {app_name}")
        closeApplication(app_name)
        return

    # Play music (Your original logic)
    if c_lower.startswith("play "):
        playMusic(c_lower)
        return

    # News (Your original logic)
    if "news" in c_lower:
        topic = "technology"
        for word in ["sports", "business", "health", "science", "entertainment", "politics"]:
            if word in c_lower:
                topic = word
                break
        fetchNews(topic)
        return

    # Greetings
    if any(word in c_lower for word in ["hello", "hi", "hey"]):
        speak("Hello boss! How can I help you today?")
        return

    # Time
    if "time" in c_lower:
        from datetime import datetime
        now = datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {now}")
        return

    # Date
    if "date" in c_lower:
        from datetime import datetime
        today = datetime.now().strftime("%B %d, %Y")
        speak(f"Today's date is {today}")
        return

    # Goodbye / Exit (Your original logic)
    if any(word in c_lower for word in ["bye", "goodbye", "exit", "quit", "stop"]):
        speak("Goodbye boss! Have a great day.")
        exit(0)

    # Fallback: Ollama AI
    speak("Let me think about that.")
    output = aiProcess(c)
    speak(output)


# ====================== MAIN LOOP (Unchanged) ======================
if __name__ == "__main__":
    print("=" * 40)
    print("        JARVIS - Voice Assistant")
    print(f"        AI Model : {OLLAMA_MODEL}")
    print("=" * 40)
    speak("Initializing Jarvis. Say Jarvis to activate me.")

    while True:
        r = sr.Recognizer()
        print("\n[Listening for wake word 'Jarvis'...]")

        try:
            with sr.Microphone() as source:
                r.adjust_for_ambient_noise(source, duration=0.5)
                audio = r.listen(source, timeout=5, phrase_time_limit=3)

            word = r.recognize_google(audio)
            print(f"[Heard] {word}")

            if word.lower() == "jarvis":
                speak("Yes boss?")
                print("[Jarvis Active] Listening for command...")

                with sr.Microphone() as source:
                    r.adjust_for_ambient_noise(source, duration=0.3)
                    audio = r.listen(source, timeout=8, phrase_time_limit=10)

                command = r.recognize_google(audio)
                print(f"[Command Received] {command}")
                processCommand(command)

        except sr.WaitTimeoutError:
            pass
        except sr.UnknownValueError:
            pass
        except sr.RequestError as e:
            print(f"[SpeechRecognition] API error: {e}")
        except Exception as e:
            print(f"[Main Loop] Error: {e}")