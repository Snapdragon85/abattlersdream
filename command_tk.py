import tkinter as tk
from tkinter import *
import random
import time

confirm = 0
selected = "null"

def hide_button(widget):
    widget.place_forget()

def show_button(widget, xpos, ypos):
    widget.place(x=xpos, y=ypos)
    
def shutDown():
    exitProgram = exit()
    exitProgram.pack()

def confirm():
    global confirm
    confirm = 1

def deny():
    global confirm
    confirm = 0

def changetext(new_text, label):
    label.configure(text=new_text)

def name():
    global selected
    name_pool = ["Jared", "Nico", "Jay", "Chris", "Roy", "Scott", "Theodore",
                "Emma", "Alexia", "Naomi", "Molly", "Julie", "Hazel", "Sebastian",
                "Nathan", "Aarav", "Joseph", "Munem", "Jivin", "Vince", "Ayrown",
                "John", "Dan", "Dilan", "Joshua", "Zakir", "Vicky", "Wallace", "Phil", "Brian",
                "Benjamin"]
    selected = "Fighter "+ random.choice(name_pool)+ " Would Like to Battle!" 

def fight():
    print("nut")