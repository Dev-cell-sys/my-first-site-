NAME=$(termux-dialog text -t "What is your name?" | grep -o '"text": "[^"]*"' | cut -d'"' -f4)
termux-vibrate -d 500
termux-torch on
termux-tts-speak "Hello $NAME, welcome back"
termux-toast "Welcome back $NAME"
termux-torch off
