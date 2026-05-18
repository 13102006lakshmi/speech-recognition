import speech_recognition as sr

# Create recognizer object
r = sr.Recognizer()

# Use microphone
with sr.Microphone() as source:
    print("Speak something...")
    
    # Reduce noise
    r.adjust_for_ambient_noise(source)
    
    # Listen to audio
    audio = r.listen(source)

try:
    # Convert speech to text
    text = r.recognize_google(audio)
    
    print("You said:", text)

except sr.UnknownValueError:
    print("Sorry, could not understand the audio")

except sr.RequestError:
    print("Internet connection error")