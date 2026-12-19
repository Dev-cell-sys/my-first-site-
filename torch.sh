#!/bin/bash
while true; do
clear
echo "=== FLASHLIGHT TOOL ==="
echo "1. Torch ON"
echo "2. Torch OFF"
echo "3. Vibrate"
echo "4. SOS Flash"
echo "5. Party Mode"
echo "0. Exit"
read -p "Choose: " choice
if [ "$choice" = "1" ]; then
termux-torch on
elif [ "$choice" = "2" ]; then
termux-torch off
elif [ "$choice" = "3" ]; then
termux-vibrate -d 1000
elif [ "$choice" = "4" ]; then
for i in 1 2 3; do termux-torch on; sleep 0.3; termux-torch off; sleep 0.3; done
elif [ "$choice" = "5" ]; then
for i in 1 2 3 4 5; do termux-torch on; termux-vibrate -d 200; sleep 0.3; termux-torch off; sleep 0.3; done
elif [ "$choice" = "0" ]; then
break
else
echo "Wrong choice"
fi
read -p "Press Enter..."
done
