import pyttsx3
import datetime
import wikipedia
import pyjokes
import keyboard
import webbrowser
import pywhatkit
import os
import time
import sys

speaker = pyttsx3.init()
speaker.setProperty("rate", 150)

def speak(text):
    try:
        speaker.say(text)
        speaker.runAndWait()
    except:
        pass

def process_command(command):

    command = command.lower().strip()

    if "spotify" in command:
        webbrowser.open("https://open.spotify.com")
        speak("Opening Spotify")
        return "Opened Spotify"

    elif "youtube" in command:
        song = command.replace("youtube", "").strip()
        pywhatkit.playonyt(song)
        speak(f"Playing {song} on YouTube")
        return f"Playing {song} on YouTube"

    elif "volume up" in command:
        keyboard.send("volume up")
        speak("Volume up")
        return "Volume up"

    elif "volume down" in command:
        keyboard.send("volume down")
        speak("Volume down")
        return "Volume down"
    

    elif "play song" in command or "search song" in command:
        song = command.replace("play song", "").replace("search song", "").replace("on spotify","").strip()

        speak(f"Searching and playing {song} on Spotify")

        # Step 1: Open Spotify
        os.system("start spotify")
        time.sleep(3)      # wait for Spotify to open

        # Step 2: Focus search (Ctrl + L works in Spotify search bar)
        keyboard.press_and_release("ctrl+l")
        time.sleep(4)

        # Step 3: Type song name
        keyboard.write(song)
        time.sleep(5)

        # Step 4: Press Enter to search
        keyboard.press_and_release("enter")
        time.sleep(2)

        # Step 5: Play first result
        keyboard.press_and_release("enter")
        time.sleep(0.3)
       
        time.sleep(0.3)
        keyboard.press_and_release("enter")

        return f"Playing {song} on Spotify"

    # ---- Normal controls (keep your existing ones) ----

    elif "pause music" in command:
        keyboard.send("play/pause media")
        speak("Paused Spotify")
        return "Paused Spotify"

    elif "next song" in command:
        keyboard.send("next track")
        speak("Next song")
        return "Next song"
    
    elif "exit" in command or "stop assistant" in command:

        speak("Your robo is shutdown.    Goodbye.")
        sys.exit(0)      # <--- yahin program band ho jata hai


    elif "wikipedia" in command:
        topic = command.replace("wikipedia", "").strip()
        try:
            info = wikipedia.summary(topic, sentences=6)
        except:
            info = "Sorry, I could not fetch information."
        speak(info[:200])
        return info

    elif "time" in command:
        t = datetime.datetime.now().strftime('%I:%M %p')
        speak(t)
        return t

    elif "joke" in command:
        j = pyjokes.get_joke()
        speak(j)
        return j

    else:
        speak("I did not understand.")
        return "I did not understand."
