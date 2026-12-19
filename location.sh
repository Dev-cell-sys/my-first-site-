#!/bin/bash
while true; do
clear
figlet -f small LOCATION
echo "1. Get my location (fast)"
echo "2. Get my location (GPS exact)"
echo "0. Back"
echo "----------------"
read -p "Choose: " c
if [ "$c" = "1" ]; then
echo "Finding you... wait small"
termux-location -p network -r once
elif [ "$c" = "2" ]; then
echo "Using GPS... fit take time"
termux-location -p gps -r once
elif [ "$c" = "0" ]; then
break
else
echo "Invalid choice"
fi
read -p "Press Enter to continue..."
done
