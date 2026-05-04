# 🤖 Jarvis - AI Voice Assistant

A fully offline AI-powered voice assistant built with Python and Ollama.
Just say **"Jarvis"** to wake it up and give commands!

---

## ✨ Features

- 🎤 **Wake word detection** — Say "Jarvis" to activate
- 🧠 **AI responses** — Powered by Ollama (runs 100% offline)
- 🌐 **Open websites** — YouTube, Google, GitHub, Reddit & more
- 💻 **Open apps** — VS Code, WhatsApp, Calculator, Word, Excel, PowerPoint, Camera & more
- ❌ **Close apps** — Close any open application by voice
- 🎵 **Play music** — From your personal music library
- 📰 **News headlines** — Fetches latest news by topic
- 🗣️ **Say / Repeat** — Say anything and Jarvis will repeat it
- ⏰ **Time & Date** — Get current time and date
- 💤 **Sleep mode** — Say "go to sleep" to pause listening
- 🔴 **Shutdown** — Say "shutdown my laptop" to power off

---

## 🛠️ Requirements

- Python 3.8+
- [Ollama](https://ollama.com) installed and running
- Microphone
- Internet (only for news and gTTS voice — AI works offline)

---

## ⚙️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/jarvis-assistant.git
cd jarvis-assistant
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up Ollama
```bash
# Install Ollama from https://ollama.com
# Then pull the model:
ollama pull llama3.2
```

### 4. Create your `.env` file
Create a `.env` file in the project root:

NEWSDATA_API_KEY=your_api_key_here

Get a free API key from [newsdata.io](https://newsdata.io)

### 5. Set up Music Library (optional)
Edit `musicLibrary.py` with your songs:
```python
music = {
    "song name": "https://youtube-link",
}
```

### 6. Run Jarvis
```bash
# First, start Ollama in a separate terminal:
ollama serve

# Then run Jarvis:
python main.py
```

---

## 🎤 Voice Commands

| Command | Action |
|---|---|
| `open youtube` | Opens YouTube |
| `open vs code` | Opens VS Code |
| `open calculator` | Opens Calculator |
| `close word` | Closes MS Word |
| `play [song name]` | Plays a song |
| `technology news` | Reads tech headlines |
| `say [anything]` | Jarvis repeats it |
| `what time is it` | Tells current time |
| `go to sleep` | Pauses assistant |
| `shutdown my laptop` | Shuts down PC |
| `goodbye` | Exits the program |

---

## 📁 Project Structure


arvis/
├── main.py            # Main assistant code
├── musicLibrary.py    # Your music links
├── requirements.txt   # Python dependencies
├── .env               # API keys (not uploaded)
├── .gitignore         # Files to ignore in Git
└── README.md          # This file

---

## 👤 Author

**Your Name**  
[GitHub](https://github.com/rajamanraj0000-pixel) • [LinkedIn](https://www.linkedin.com/in/aman-raj-7a043a377/)

---

## 📜 License

MIT License — free to use and modify.