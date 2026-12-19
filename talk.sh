#!/bin/bash
while true; do
clear
figlet -f small PHONE TALK
echo "1. Type and phone go talk"
echo "2. Test voice"
echo "0. Back"
echo "----------------"
read -p "Choose: " c
if [ "$c" = "1" ]; then
read -p "Type wetin phone go talk: " text
termux-tts-speak "$text"
elif [ "$c" = "2" ]; then
termux-tts-speak "Hello Rilwan, I am your phone. Welcome to Mega App"
elif [ "$c" = "0" ]; then
break
else
echo "Invalid choice"
fi
read -p "Press Enter to continue..."
done
