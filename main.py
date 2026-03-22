from http import client
from imaplib import Commands

import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests
from openai import OpenAI


# pip install pocketsphinx

recognizer=sr.Recognizer()
engine = pyttsx3.init() 

newsapi="24f99562f8b74894a390d6b53280b16b"

def speak(text):
    print(f"Peaking:{text}")
    engine.stop()  
    engine.say(text)
    engine.runAndWait()

def aiProcess(command):
     client = OpenAI( api_key="24f99562f8b74894a390d6b53280b16b",
)

completion = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": Commands}
    ]
)

print(completion.choices[0].message)


def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
            webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
            webbrowser.open("https://www.youtube.com/")
    elif "open linkdin" in c.lower():
            webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
         song=c.lower().split(" ")[1]
         link = musiclibrary.music.get(song)
         if link:
             webbrowser.open(link)
         else:
              speak("song not found")
    elif "news" in c.lower():
         r=requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
    if r.status_code==200:
        data = r.json()

        articles = data["articles"]

        for article in articles:
                speak(article["title"])
            
    else:
         #let open AI handle the request 
          pass  
  


if __name__=="__main__":
    speak("initializing jarvis..")
    while True:

        #listen for the wake word "jarvis"
        #obtain audio from microphone


        r=sr.Recognizer()
    
          #recognize speech using google
        print("recognizing...")
        try:
            with sr.Microphone() as source:
              print("listening....")
              audio=r.listen(source,timeout=2,phrase_time_limit=1)
            command=r.recognize_google(audio)
            if command.lower() == "jarvis":
                speak("Ya")

                #listen for command
                with sr.Microphone() as source:
                    print("jarvis active....")
                    audio=r.listen(source)
                    command=r.recognize_google(audio)
                    processCommand(command)



        except Exception as e:
            print("error;{0}".format(e))
