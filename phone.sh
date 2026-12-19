#!/bin/bash
while true; do
clear
echo "=== PHONE INFO TOOL ==="
echo "1. Show Date"
echo "2. Battery Status"
echo "3. Storage Space"
echo "4. Phone Model"
echo "5. RAM Info"
echo "6. WiFi Info"
echo "0. Exit"
read -p "Choose: " choice
if [ "$choice" = "1" ]; then
date
elif [ "$choice" = "2" ]; then
termux-battery-status
elif [ "$choice" = "3" ]; then
df -h /data
elif [ "$choice" = "4" ]; then
getprop ro.product.brand; getprop ro.product.model; getprop ro.build.version.release
elif [ "$choice" = "5" ]; then
free -h
elif [ "$choice" = "6" ]; then
termux-wifi-connectioninfo
elif [ "$choice" = "0" ]; then
break
else
echo "Wrong choice"
fi
read -p "Press Enter..."
done
