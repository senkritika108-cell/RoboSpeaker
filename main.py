import pyttsx3
engine = pyttsx3.init()

print("Welcome to Robospeaker 1.1. Created by Kritika")
while True:
    x = input("Enter what do you want me to speak?: ")
    if x.lower()=="q":
        print("Goodbye!")
        break
    engine.say(x)
    engine.runAndWait()
    engine.stop()



