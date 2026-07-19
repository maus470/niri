#!/usr/bin/env python3
import os
import sys
import subprocess
from pathlib import Path

execute = sys.argv[1]
pgrep = sys.argv[2]
workspace = sys.argv[3]

STATE_FILE = os.path.expanduser("~/.config/niri/state_file")

def get_workspaces():
    workspaces = subprocess.run(
        ["niri", "msg", "workspaces"], 
        capture_output=True, 
        text=True
    )
    return workspaces.stdout

def get_process():
    output = subprocess.run(
        ["pgrep", pgrep], 
        capture_output=True, 
        text=True
    )
    return output.stdout

def get_previous_workspace():
    output = subprocess.run(
    ["cat", STATE_FILE], 
    capture_output=True, 
    text=True
    )
    return output.stdout

def get_current_workspace():
    workspaces = get_workspaces().split("\n")
    for str in workspaces:
        if "*" in str:
            return str[3]

def start():
    # print(sys.argv[0])
    # print(sys.argv[1:])

    # execute = sys.argv[1]
    # pgrep = sys.argv[2]
    # workspace = sys.argv[3]



    result = get_process()
    # print(result)

    # if (result == "" or result == 256 or result == "256"): # checks if the program is not running
    if (result == ""): # checks if the program is not running
        os.system(f"niri msg action focus-workspace {workspace} && {execute}")
        return
    else: # if running, checks if the current workspace is the program's workspace
        workspaces = get_workspaces().split("\n")
        for str in workspaces:
            print(str)
            if "*" in str and workspace in str:
                # prev_workspace = subprocess.run( # read previous workspace from file
                # ["cat", STATE_FILE], 
                # capture_output=True, 
                # text=True
                # ).stdout
                prev_workspace = get_previous_workspace()


                # print(f"workspace {prev_workspace}")
                os.system(f"niri msg action focus-workspace {prev_workspace}")
                return
        os.system(f"echo {get_current_workspace()} > ~/.config/niri/state_file")
        os.system(f"niri msg action focus-workspace {workspace}")


start()

# workspaces = os.system("niri msg workspaces").split("\n")
# workspaces = os.system("niri msg workspaces")



# print(workspaces)