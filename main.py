import speech_recognition as sr
import pyautogui
import time

r = sr.Recognizer()
m = sr.Microphone()

# This function will run EVERY time the background thread hears something
def callback(recognizer, audio):
    try:
        # Translate the audio
        command = recognizer.recognize_google(audio).lower()
        print(f"Background heard: {command}")

        # Execute the "Hands" (PyAutoGUI)
        if 'open' in command:
            pyautogui.press('f5')
        elif 'next' in command:
            pyautogui.press('right')
        elif 'back' in command:
            pyautogui.press('left')
        elif 'stop' in command:
            pyautogui.press('esc')
            print("Stopping...")
            # We will use a global variable to stop the whole script
            global running
            running = False

    except sr.UnknownValueError:
        # It heard noise but not a word; we do nothing
        pass
    except sr.RequestError:
        print("Internet connection error")

# --- START THE BACKGROUND LISTENER ---
with m as source:
    r.adjust_for_ambient_noise(source)

# This starts a background thread that calls our 'callback' function
stop_listening = r.listen_in_background(m, callback)

print("Project is running in the background! You can use WPS now.")
running = True
while running:
    time.sleep(0.1)  # Keeps the main program alive while the background thread works

stop_listening(wait_for_stop=False) # Properly shuts down the mic