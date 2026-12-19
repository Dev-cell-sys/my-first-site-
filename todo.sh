#!/bin/bash
touch todo.txt
while true; do
clear
figlet -f small TO DO
echo "1. View my tasks"
echo "2. Add new task"
echo "3. Delete a task"
echo "0. Back"
echo "----------------"
read -p "Choose: " c
if [ "$c" = "1" ]; then
echo "--- MY TASKS ---"
nl -w2 -s". " todo.txt
elif [ "$c" = "2" ]; then
read -p "Enter task: " task
echo "$task" >> todo.txt
echo "Task added!"
elif [ "$c" = "3" ]; then
nl -w2 -s". " todo.txt
read -p "Enter task number to delete: " n
sed -i "${n}d" todo.txt
echo "Task deleted!"
elif [ "$c" = "0" ]; then
break
else
echo "Invalid choice"
fi
read -p "Press Enter to continue..."
done
