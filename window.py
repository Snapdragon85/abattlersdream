import tkinter as tk
from tkinter import *

import command_tk

def battlebuttonsshow():
    command_tk.show_button(B_FIGHT, 15, 500)
    command_tk.show_button(B_SHOP, 160, 500)
    command_tk.show_button(B_INFO, 305, 500)
    command_tk.show_button(B_QUIT, 435, 500)

def hidebattlebuttons():
    command_tk.hide_button(B_FIGHT)
    command_tk.hide_button(B_SHOP)
    command_tk.hide_button(B_INFO)
    command_tk.hide_button(B_QUIT)

root = tk.Tk()

root.title("A Battler's Dream")
root.configure(background="navy")
root.geometry("600x600")
root.resizable(False, False)

ScreenText = Label(root, 
                   text="A BATTLER'S DREAM \n Start?", 
                   font=("Arial", 20), 
                   background="navy",
                   fg="White"
                   )


B1 = Button(root, 
            text="Yes", 
            command=lambda: [
                command_tk.hide_button(B1), 
                command_tk.hide_button(B2),
                command_tk.changetext("Fight Started!", ScreenText),
                command_tk.name(),
                command_tk.changetext(command_tk.selected, ScreenText),
                battlebuttonsshow()
                ], 
            width=40, 
            height=5
            )
B2 = Button(root, 
            text="No", 
            command=lambda: [
                command_tk.hide_button(B1), 
                command_tk.hide_button(B2), 
                command_tk.shutDown()
            ], 
            width=40, 
            height=5
            )
B_FIGHT = Button(root,
                 text="Fight",
                 width=20,
                 height=5
                 )
B_SHOP = Button(root,
                text="Shop",
                width=20,
                height=5
                )
B_INFO = Button(root,
                text="Info",
                width=20,
                height=5
                )
B_QUIT = Button(root,
                text="QUIT",
                width=20,
                height=5,
                command=lambda: [
                    command_tk.shutDown()
                ]
                )

B1.place(x=15, y=500)
B2.place(x=305, y=500)
ScreenText.place(relx=0.5, rely=0.5, anchor="center")


root.mainloop()