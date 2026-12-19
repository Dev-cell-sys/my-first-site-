#!/bin/bash
while true; do
clear
figlet -f small WIFI INFO
echo "1. My WiFi connection"
echo "2. Scan nearby WiFi"
echo "0. Back"
echo "----------------"
read -p "Choose: " c
if [ "$c" = "1" ]; then
termux-wifi-connectioninfo
elif [ "$c" = "2" ]; then
echo "Scanning... wait small"
termux-wifi-scaninfo | grep -E "ssid|level"
elif [ "$c" = "0" ]; then
break
else
echo "Invalid choice"
fi
read -p "Press Enter to continue..."
done
