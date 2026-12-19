#!/bin/bash
while true; do
clear
figlet -f small QR MAKER
echo "1. Make QR code"
echo "0. Back"
echo "----------------"
read -p "Choose: " c
if [ "$c" = "1" ]; then
read -p "Enter text or link: " text
data=$(echo "$text" | sed 's/ /%20/g')
curl -s "https://api.qrserver.com/v1/create-qr-code/?size=500x500&data=$data" -o qr.png
echo "QR saved as qr.png"
echo "Opening am..."
termux-open qr.png
elif [ "$c" = "0" ]; then
break
else
echo "Invalid choice"
fi
read -p "Press Enter to continue..."
done
