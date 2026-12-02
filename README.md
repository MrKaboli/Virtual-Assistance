# Kaboli Virtual Assistant

A voice-activated Python personal assistant that listens to spoken commands via your microphone, responds using text-to-speech, and performs everyday web, information, and entertainment tasks.

## Features
- **Voice Recognition & Speech Synthesis:** Captures microphone input using Google Speech Recognition and replies aloud with `pyttsx3` (configured for macOS system voices).
- **Web & Media Automation:** Opens YouTube or Google in your default browser, searches the web, and plays requested videos directly on YouTube.
- **Knowledge & Utilities:** Fetches one-sentence summaries from Wikipedia, checks live stock prices via Yahoo Finance, tells programming jokes, and reports the current day and time.

## Supported Voice Commands

| Voice Command | Action |
| :--- | :--- |
| **"Open YouTube"** | Launches YouTube in your web browser |
| **"Open browser"** | Opens Google in your web browser |
| **"What's today"** | Speaks the current day of the week |
| **"What's time"** | Speaks the current hour and minute |
| **"Search Wikipedia for [topic]"** | Reads a one-sentence Wikipedia summary for the topic |
| **"Search internet for [query]"** | Runs a Google search for your query |
| **"Play [song/video]"** | Plays the requested media on YouTube |
| **"Joke"** | Tells random programming jokes |
| **"What is the [Apple/Google/Amazon] stock price"** | Fetches and speaks the current market price |
| **"Goodbye"** | Ends the session and closes the assistant |

## Prerequisites
- **Python 3.12** (or Python 3.8+)
- Working microphone and internet connection
- **macOS** (configured to use Apple's built-in speech synthesis voices by default)

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd Virtual-Assistance
   ```

2. **Install required libraries:**
   ```bash
   pip install pyttsx3 SpeechRecognition pywhatkit yfinance pyjokes wikipedia pyaudio
   ```
   *(Note: On macOS, if `pyaudio` fails to install, run `brew install portaudio` first and then `pip install pyaudio`.)*

3. **Run the assistant:**
   ```bash
   python "virtual assistance.py"
   ```
