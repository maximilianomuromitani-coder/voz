import pyttsx3

def vocaloid(text):
    engine = pyttsx3.init()
    volume = engine.getProperty('volume')
    print (volume)
    engine.setProperty('volume',0.1)
    engine.say(text)
    engine.runAndWait()

