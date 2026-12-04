import tkinter as tk
from tkinter import *

import command_tk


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
                command_tk.changetext("Fight Started!", ScreenText)
                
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
quit = Button(
    root,
    text="Press to Quit",
    command= lambda: command_tk.shutDown()
)

B1.place(x=15, y=500)
B2.place(x=305, y=500)
quit.place(x=0, y=0)
ScreenText.place(relx=0.5, rely=0.5, anchor="center")


root.mainloop()