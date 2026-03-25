import time 
import pyttsx3
a = int(input("Enter time in seconds: "))
for i in reversed(range(1,a+1)):
    seconds = i % 60
    minutes = int(i / 60) % 60
    hours = int(i/3600) % 60
    time.sleep(1)
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
n = pyttsx3.init()
n.say("")
n.runAndWait()
print("")