import os
name = input("What is your name? ")
os.system("termux-vibrate -d 500")
os.system(f"termux-toast 'Welcome back {name}'")
os.system(f"termux-tts-speak 'Hello {name}, welcome to Python'")
print(f"Done {name}!")
