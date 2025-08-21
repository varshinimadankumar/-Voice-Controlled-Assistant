import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import os
import pyjokes
import requests

# --------------------------
# Speak function (re-init every time)
# --------------------------
def speak(text):
    import pyttsx3
    engine = pyttsx3.init("sapi5")
    engine.setProperty("rate", 170)
    engine.setProperty("volume", 1)

    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[0].id)  # change to voices[1] if silent

    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()
    engine.stop()

# --------------------------
# Listen function (mic input)
# --------------------------
def listen_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        command = recognizer.recognize_google(audio, language="en-in")
        print(f"You said: {command}")
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I did not understand that.")
        return ""
    except sr.RequestError:
        speak("Network error. Please check your connection.")
        return ""

# --------------------------
# Main Assistant Logic
# --------------------------
def run_assistant():
    speak("Hello! I am your voice assistant. How can I help you today?")

    while True:
        command = listen_command()

        if "time" in command:
            time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {time}")

        elif "date" in command:
            date = datetime.datetime.now().strftime("%B %d, %Y")
            speak(f"Today's date is {date}")

        elif "open notepad" in command:
            speak("Opening Notepad")
            os.system("notepad.exe")

        elif "open browser" in command:
            speak("Opening your browser")
            webbrowser.open("https://www.google.com")

        elif "search" in command:
            query = command.replace("search", "").strip()
            if query:
                speak(f"Searching for {query}")
                webbrowser.open(f"https://www.google.com/search?q={query}")
            else:
                speak("What should I search for?")

        elif "joke" in command:
            joke = pyjokes.get_joke()
            speak(joke)

        elif "news" in command:
            speak("Fetching the latest news headlines.")
            try:
                url = "https://newsapi.org/v2/top-headlines?country=us&apiKey=demo"  # Replace 'demo' with your API key
                response = requests.get(url).json()
                articles = response.get("articles", [])
                for article in articles[:5]:
                    speak(article["title"])
            except:
                speak("Sorry, I could not fetch the news.")

        elif "note" in command:
            speak("What should I write down?")
            note = listen_command()
            with open("notes.txt", "a") as f:
                f.write(note + "\n")
            speak("Note saved.")

        elif "exit" in command or "quit" in command or "stop" in command:
            speak("Goodbye! Have a nice day.")
            break

        elif command != "":
            speak("Sorry, I don't know that command yet.")

# --------------------------
# Run
# --------------------------
if __name__ == "__main__":
    run_assistant()
