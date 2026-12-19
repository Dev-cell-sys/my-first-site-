#!/bin/bash
while true; do
clear
figlet -f small BATTERY
echo "1. Check battery + talk"
echo "2. Alarm test (vibrate)"
echo "0. Back"
echo "----------------"
read -p "Choose: " c
if [ "$c" = "1" ]; then
level=$(termux-battery-status | grep percentage | tr -dc '0-9')
echo "Battery: $level%"
termux-tts-speak "Your battery is $level percent"
if [ "$level" -le 20 ]; then
echo "WARNING: Battery low!"
termux-vibrate -d 1000
termux-tts-speak "Warning, battery low, please charge"
elif [ "$level" -ge 90 ]; then
echo "Battery almost full!"
termux-tts-speak "Battery almost full"
else
echo "Battery level is okay"
fi
elif [ "$c" = "2" ]; then
for i in 1 2 3; do termux-vibrate -d 500; sleep 0.5; done
termux-tts-speak "Alarm test complete"
elif [ "$c" = "0" ]; then
break
else
echo "Invalid choice"
fi
read -p "Press Enter to continue..."
done
