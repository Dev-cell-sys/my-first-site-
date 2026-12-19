#!/bin/bash
while true; do
clear
figlet -f small PASSWORD
echo "1. Generate 12 characters"
echo "2. Generate 16 characters (strong)"
echo "3. Custom length"
echo "0. Back"
echo "----------------"
read -p "Choose: " c
if [ "$c" = "1" ]; then
pass=$(tr -dc 'A-Za-z0-9!@#$%' < /dev/urandom | head -c 12)
echo "Password: $pass"
echo "$pass" | termux-clipboard-set
echo "Copied to clipboard!"
elif [ "$c" = "2" ]; then
pass=$(tr -dc 'A-Za-z0-9!@#$%' < /dev/urandom | head -c 16)
echo "Password: $pass"
echo "$pass" | termux-clipboard-set
echo "Copied to clipboard!"
elif [ "$c" = "3" ]; then
read -p "How many characters? " len
pass=$(tr -dc 'A-Za-z0-9!@#$%' < /dev/urandom | head -c "$len")
echo "Password: $pass"
echo "$pass" | termux-clipboard-set
echo "Copied to clipboard!"
elif [ "$c" = "0" ]; then
break
else
echo "Invalid choice"
fi
read -p "Press Enter to continue..."
done
