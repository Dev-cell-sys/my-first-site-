#!/bin/bash
while true; do
clear
figlet -f small WEATHER
echo "1. Abuja weather now"
echo "2. Abuja 3 days forecast"
echo "3. Check another city"
echo "0. Back"
echo "----------------"
read -p "Choose: " c
if [ "$c" = "1" ]; then
curl -s "wttr.in/Abuja?format=%l:+%C+%t+feels+%f,+Humidity+%h,+Wind+%w"
echo
elif [ "$c" = "2" ]; then
curl -s "wttr.in/Abuja?3"
elif [ "$c" = "3" ]; then
read -p "Enter city name: " city
curl -s "wttr.in/$city?format=%l:+%C+%t+feels+%f,+Humidity+%h,+Wind+%w"
echo
elif [ "$c" = "0" ]; then
break
else
echo "Invalid choice"
fi
read -p "Press Enter to continue..."
done
