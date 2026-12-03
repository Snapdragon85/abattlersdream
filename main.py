import time
import sys

import command
import window
import command_tk

print("A BATTLER'S DREAM")

start = input("Begin game? (y/n)")
if start == "y":
    print("Begin Fight!")
    command_tk.changetext(window.ScreenText, "Begin Fight!")
    command.clear()
    command.battle()

if start == "n":
    print("Maybe next time!")
    time.sleep(1)
    sys.exit()