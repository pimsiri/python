{\rtf1\ansi\ansicpg1252\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 # Simple To-Do List Manager\
\
tasks = []\
\
def show_tasks():\
    print("\\nYour Tasks:")\
    if not tasks:\
        print("No tasks yet.")\
    else:\
        for i, task in enumerate(tasks, 1):\
            print(f"\{i\}. \{task\}")\
\
while True:\
    print("\\nOptions: add / view / remove / quit")\
    choice = input("Choose an option: ").lower()\
\
    if choice == "add":\
        task = input("Enter a new task: ")\
        tasks.append(task)\
        print("Task added.")\
\
    elif choice == "view":\
        show_tasks()\
\
    elif choice == "remove":\
        show_tasks()\
        num = int(input("Enter task number to remove: "))\
        if 0 < num <= len(tasks):\
            tasks.pop(num - 1)\
            print("Task removed.")\
        else:\
            print("Invalid number.")\
\
    elif choice == "quit":\
        print("Goodbye!")\
        break\
\
    else:\
        print("Invalid option.")}