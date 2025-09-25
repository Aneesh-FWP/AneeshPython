import os
import subprocess

def execute_command(command):
    subprocess.run(
        command.split(" "), 
        check = True,
    )

pName = input("Enter a project name🍨💥💥🤓: ")
aName = input("Enter a app name🍨💥💥🤓: ")

execute_command(f"django-admin.exe startproject {pName}")
os.chdir(pName)
execute_command(f"django-admin.exe startapp {aName}")

os.chdir(pName)
file1 = open("settings.py","r+")
