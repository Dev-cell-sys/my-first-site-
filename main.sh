#!/bin/bash
while true; do
clear
figlet -f small MEGA APP
echo "1. Hacker Menu (50 Tools)"
echo "2. Phone Info"
echo "3. Torch + Vibrate"
echo "4. Phone Talk"
echo "5. Battery Alarm"
echo "6. Password Generator"
echo "7. WiFi Info"
echo "8. Weather Info"
echo "9. To-Do List"
echo "10. My Location"
echo "11. Calculator"
echo "0. Exit"
echo "----------------"
read -p "Choose: " c
if [ "$c" = "1" ]; then
bash rilwan_lab/hacker/menu2.sh
elif [ "$c" = "2" ]; then
bash phone.sh
elif [ "$c" = "3" ]; then
bash torch.sh
elif [ "$c" = "4" ]; then
bash talk.sh
elif [ "$c" = "5" ]; then
bash battery.sh
elif [ "$c" = "6" ]; then
bash pass.sh
elif [ "$c" = "7" ]; then
bash wifi.sh
elif [ "$c" = "8" ]; then
bash weather.sh
elif [ "$c" = "9" ]; then
bash todo.sh
elif [ "$c" = "10" ]; then
bash location.sh
elif [ "$c" = "11" ]; then
bash calc.sh
elif [ "$c" = "11" ]; then
bash calc.sh
elif [ "$c" = "0" ]; then
echo "Bye!"
break
else
echo "Invalid choice"
fi
read -p "Press Enter to continue..."
done
