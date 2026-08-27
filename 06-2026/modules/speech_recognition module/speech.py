'''import pyttsx3
engine = pyttsx3.init()
engine.say("Hello i am vaishnavi ")
engine.say("hii assistant")
engine.runAndWait()'''



import speech_recognition as sr 
r=sr.Recognizer()

with sr.Microphone() as source:
    print("Speak Anything :")
    audio =r.listen(source)
    try:
        text=r.recognize_google(audio)
        print("You said :{}".format(text))
    except:
        print("Sorry could not recognize your voice ")



