import speech_recognition as sr
import webbrowser
import pyttsx3
import time
import musiclibrary
import google.generativeai as genai

# ---------- GEMINI SETUP ----------
genai.configure(api_key="AIzaSyC47gKgmjaaPAMaBcL1g-IUja-bU7OMBbw")  # Replace with your Gemini API key

# Initialize speech recognizer
r = sr.Recognizer()

# ---------- SPEAK FUNCTION ----------
def speak(text):
    print(f"Speaking: {text}")
    text = text.replace("*", "").replace("#", "")  # Remove unwanted chars
    engine = pyttsx3.init()    
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    time.sleep(0.3)

# ---------- GEMINI THINKING ----------
def ask_gemini(prompt):
    speak("Alright lets see...")
    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error with Gemini: {e}"

# ---------- COMMAND PROCESSING ----------
def processcommand(c):
    print(f"Processing command: {c}")
    
    # Fixed rules for special cases
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibrary.music.get(song, None)
        if link:
            webbrowser.open(link)
        else:
            speak("Sorry, I couldn't find that song.")
    else:
        # Let Gemini handle general conversation or other requests
        gemini_reply = ask_gemini(c)
        speak(gemini_reply)

# ---------- MAIN ----------
if __name__=="__main__":
    speak("Starting Jarvis...")
    
    while True:        
        print("Recognising....")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=5, phrase_time_limit=5)
            word = r.recognize_google(audio)
            print(f"You said: {word}")
            if word.lower() == "jarvis":
                speak("Yes baby gurl")
                time.sleep(0.5)
                
                # Listen for command
                with sr.Microphone() as source:
                    print("Jarvis active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    processcommand(command)
        except Exception as e:
            print(f"Error: {e}")
