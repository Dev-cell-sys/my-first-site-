#!/bin/bash
while true; do
clear
figlet -f small CALC
echo "1. Add +"
echo "2. Subtract -"
echo "3. Multiply x"
echo "4. Divide /"
echo "0. Back"
echo "----------------"
read -p "Choose: " c
if [ "$c" = "0" ]; then
break
fi
read -p "Enter first number: " a
read -p "Enter second number: " b
if [ "$c" = "1" ]; then
awk "BEGIN{print \"$a + $b =\", $a+$b}"
elif [ "$c" = "2" ]; then
awk "BEGIN{print \"$a - $b =\", $a-$b}"
elif [ "$c" = "3" ]; then
awk "BEGIN{print \"$a x $b =\", $a*$b}"
elif [ "$c" = "4" ]; then
awk "BEGIN{if($b==0) print \"Cannot divide by 0\"; else print \"$a / $b =\", $a/$b}"
else
echo "Invalid choice"
fi
read -p "Press Enter to continue..."
done
