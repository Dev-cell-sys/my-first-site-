NAME=$(termux-dialog text -t "What is your name?" | grep -o '"text": "[^"]*"' | cut -d'"' -f4)
BAT=$(termux-battery-status | grep -o '"percentage": [0-9]*' | grep -o '[0-9]*')
LOC=$(termux-location -p network)
LAT=$(echo $LOC | grep -o '"latitude": [^,]*' | cut -d' ' -f2)
LON=$(echo $LOC | grep -o '"longitude": [^,]*' | cut -d' ' -f2)
termux-vibrate -d 500
termux-torch on
termux-tts-speak "Hello $NAME, your battery is $BAT percent, I found your location"
termux-toast "You are at $LAT, $LON"
termux-torch off
