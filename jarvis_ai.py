import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import pyjokes
import os
import time


def sptext():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        try:
            print("recognizing...")
            data = recognizer.recognize_google(audio)
            print(f"You said: {data}")
            return data.lower()
        except sr.UnknownValueError:
            print("Not Understandable")
            return ""
        except sr.RequestError:
            print("Speech service error")
            return ""


def speechtx(x):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    rate = engine.getProperty('rate')
    engine.setProperty('rate', 120)
    engine.say(x)
    engine.runAndWait()


if __name__ == '__main__':
    # First, listen for the wake word
    speechtx("Hello, I'm listening for wake word")
    print("Say 'hey Deep' to activate...")

    text = sptext()
    if text and "hey deep" in text:
        speechtx("Yes, how can I help you?")

        while True:
            print("Listening for command...")
            data1 = sptext()

            if not data1:
                continue

            if "your name" in data1:
                name = "My name is Jarvis"
                speechtx(name)
            elif "old are you" in data1 or "how old" in data1:
                age = "I am two years old"
                speechtx(age)
            elif "time" in data1:
                current_time = datetime.datetime.now().strftime("%I:%M %p")
                speechtx(f"The time is {current_time}")
            elif "youtube" in data1:
                speechtx("Opening YouTube")
                webbrowser.open("https://www.youtube.com/")
            elif "joke" in data1:
                joke_1 = pyjokes.get_joke(language="en", category="all")
                print(joke_1)
                speechtx(joke_1)
            elif "play song" in data1 or "play music" in data1:
                # Fix the path - use raw string or double backslashes
                add = r"C:\Users\deepp\Downloads\si"  # Verify this path exists!
                try:
                    listsong = os.listdir(add)
                    if listsong:
                        print(f"Found songs: {listsong}")
                        os.startfile(os.path.join(add, listsong[0]))
                        speechtx("Playing first song")
                    else:
                        speechtx("No songs found in the directory")
                except FileNotFoundError:
                    speechtx("Music directory not found")
            elif "exit" in data1 or "quit" in data1 or "bye" in data1:
                speechtx("Thank you, goodbye!")
                break

            time.sleep(1)  # Reduced sleep time for better responsiveness
    else:
        print("Wake word not detected")
        speechtx("Wake word not detected, exiting")
