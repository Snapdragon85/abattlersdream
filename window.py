import tkinter as tk
from tkinter import *

import command_tk
import command

def battlebuttonsshow():
    command_tk.show_button(B_FIGHT, 15, 500)
    command_tk.show_button(B_SHOP, 160, 500)
    command_tk.show_button(B_INFO, 305, 500)
    command_tk.show_button(B_QUIT, 435, 500)

def battlebuttonshide():
    command_tk.hide_button(B_FIGHT)
    command_tk.hide_button(B_SHOP)
    command_tk.hide_button(B_INFO)
    command_tk.hide_button(B_QUIT)

def shopbuttonsshow():
    command_tk.show_button(B_SHOP_BUYDAMAGE, 15, 500)
    command_tk.show_button(B_SHOP_BUYHEAL, 160, 500)
    command_tk.show_button(B_SHOP_INFO, 305, 500)
    command_tk.show_button(B_SHOP_RETURN, 435, 500)

def shopbuttonshide():
    command_tk.hide_button(B_SHOP_BUYDAMAGE)
    command_tk.hide_button(B_SHOP_BUYHEAL)
    command_tk.hide_button(B_SHOP_INFO)
    command_tk.hide_button(B_SHOP_RETURN)

def damagebuttonsshow():
    command_tk.show_button(B_SHOP_BUYDAMAGE_CONFIRM, 15, 500)
    command_tk.show_button(B_SHOP_BUYDAMAGE_DENY, 305, 500)

def damagebuttonshide():
    command_tk.hide_button(B_SHOP_BUYDAMAGE_CONFIRM)
    command_tk.hide_button(B_SHOP_BUYDAMAGE_DENY)

def healbuttonsshow():
    command_tk.show_button(B_SHOP_BUYHEAL_CONFIRM, 15, 500)
    command_tk.show_button(B_SHOP_BUYHEAL_DENY, 305, 500)

def healbuttonshide():
    command_tk.hide_button(B_SHOP_BUYHEAL_CONFIRM)
    command_tk.hide_button(B_SHOP_BUYHEAL_DENY)

def infobuttonsshow():
    command_tk.show_button(B_INFO_BACK, 15, 500)

def infobuttonshide():
    command_tk.hide_button(B_INFO_BACK)

def showhealthstats():
    PlayerHealthLabel.place(x=15, y=475)
    EnemyHealthLabel.place(x=435, y=475)

def updatehealthstats():
    command_tk.changetext(f"Player Health: {command.PlayerHealth}", PlayerHealthLabel)
    command_tk.changetext(f"Enemy Health: {command.EnemyHealth}", EnemyHealthLabel)

def showgoldstat():
    PlayerGold.place(x=250, y=475)

def updategoldstat():
    command_tk.changetext(f"Gold: {command.PlayerGold}", PlayerGold)

def battlewon():
    command.EnemyHealth = command.EnemyMaxHealth
    command_tk.name()
    command_tk.changetext(command_tk.selected, ScreenText)
    battlebuttonsshow()
    updatehealthstats()

def getpaid():
    command.AddedGold = command.ShopUpgradePrice * 0.7
    command.PlayerGold += command.ShopUpgradePrice * 0.7
    updategoldstat()

def buydamage():
    if command.PlayerGold < command.ShopUpgradePrice:
        command_tk.changetext("Not enough Gold!", ScreenText)
        damagebuttonshide()
        shopbuttonsshow()
        root.after(800, lambda: command_tk.changetext("Anything else catch your eye?", ScreenText))
    if command.PlayerGold >= command.ShopUpgradePrice:
        command.PlayerGold -= command.ShopUpgradePrice
        command.PlayerDamage += 2
        command.PlayerMaxHealth + 5
        command.EnemyMaxHealth += 5
        command.EnemyDamage += 2
        command.ShopUpgradePrice += 5
        command_tk.changetext("A deals a Deal!", ScreenText)
        B_SHOP_BUYDAMAGE.config(text=f"Upgrade \n (Costs: {command.ShopUpgradePrice}g)")
        B_SHOP_BUYDAMAGE_CONFIRM.config(text=f"Confirm \n (Costs: {command.ShopUpgradePrice}g)")
        updategoldstat()
        updatehealthstats()
        damagebuttonshide()
        shopbuttonsshow()

def buyheal():
    if command.PlayerGold < command.ShopHealPrice:
        healbuttonshide()
        shopbuttonsshow()
        command_tk.changetext("Not enough Gold!", ScreenText)
        root.after(800, lambda: command_tk.changetext("Anything else catch your eye?", ScreenText))

    if command.PlayerGold >= command.ShopHealPrice:
        command.PlayerGold -= command.ShopHealPrice
        command.PlayerHealth = command.PlayerMaxHealth
        command_tk.changetext("A deals a Deal!", ScreenText)
        updategoldstat()
        updatehealthstats()
        healbuttonshide()
        shopbuttonsshow()

def damageturn():
    battlebuttonshide()
    command.playerdamageturn()
    updatehealthstats()
    command_tk.changetext(f"Dealt {command.PlayerDamage} Damage!", ScreenText)
    if command.EnemyHealth <= 0: 
        root.after(2000, lambda: command_tk.changetext("Battle Won!", ScreenText)),
        root.after(4000, lambda: [getpaid(), command_tk.changetext(f"Recieved {command.AddedGold} Gold!", ScreenText)])
        root.after(6000, battlewon)
    else: 
        root.after(2000, lambda: command_tk.changetext(f"Took {command.EnemyDamage} Damage!", ScreenText))
        command.enemydamageturn()
        updatehealthstats()
        if command.PlayerHealth <= 0:
            root.after(4000, lambda: command_tk.changetext("GAME OVER", ScreenText))
            root.after(6000, lambda: command_tk.shutDown(root))
        else:
            root.after(4000, lambda: [battlebuttonsshow(), command_tk.changetext("What will you do?", ScreenText)])
        

root = tk.Tk()

root.title("A Battler's Dream")
root.configure(background="navy")
root.geometry("600x600")
root.resizable(False, False)

ScreenText = Label(root, 
                   text="A BATTLER'S DREAM \n Start?", 
                   font=("Arial", 20), 
                   background="navy",
                   fg="White",
                   wraplength=500
                   )

PlayerHealthLabel = Label(root,
                          text=f"Player Health: {command.PlayerHealth}",
                          background="navy",
                          fg="White"
                          )
EnemyHealthLabel = Label(root,
                         text=f"Player Health: {command.EnemyHealth}",
                         background="navy",
                         fg="White"
                         )
PlayerGold = Label(root,
                   text=f"Gold: {command.PlayerGold}",
                   background="navy",
                   fg="white"
                   )


B1 = Button(root, 
            text="Yes", 
            command=lambda: [
                command_tk.hide_button(B1), 
                command_tk.hide_button(B2),
                command_tk.changetext("Fight Started!", ScreenText),
                command_tk.name(),
                command_tk.changetext(command_tk.selected, ScreenText),
                battlebuttonsshow(),
                showhealthstats(),
                showgoldstat()
                ], 
            width=40, 
            height=5
            )
B2 = Button(root, 
            text="No", 
            command=lambda: [
                command_tk.hide_button(B1), 
                command_tk.hide_button(B2), 
                command_tk.shutDown(root)
            ], 
            width=40, 
            height=5,
            bg="red",
            fg="white"
            )


B_FIGHT = Button(root,
                 text="Fight",
                 width=20,
                 height=5,
                 command=lambda: [
                     damageturn()
                 ],
                 bg="lightgreen"
                 )
B_SHOP = Button(root,
                text="Shop",
                width=20,
                height=5,
                command=lambda: [
                    battlebuttonshide(),
                    shopbuttonsshow(),
                    command_tk.changetext("Welcome to the Shop! \n What would you like?", ScreenText)
                ],
                bg="lightyellow"
                )
B_INFO = Button(root,
                text="Info",
                width=20,
                height=5,
                command=lambda: [
                    battlebuttonshide(),
                    infobuttonsshow(),
                    command_tk.changetext("Welcome to A Battler's Dream! The game is simple: Fight other battlers and level up! You can purchase upgrades in the shop! Have fun!", ScreenText)
                ],
                bg="lightgrey"
                )
B_QUIT = Button(root,
                text="QUIT",
                width=20,
                height=5,
                command=lambda: [
                    command_tk.shutDown(root)
                ],
                bg="red",
                fg="white"
                )


B_SHOP_BUYDAMAGE = Button(root,
                          text=f"Upgrade \n (Costs: {command.ShopUpgradePrice}g)",
                          width=20,
                          height=5,
                          command=lambda: [
                              damagebuttonsshow(),
                              shopbuttonshide()
                          ],
                          bg="lightyellow"
                          )
B_SHOP_BUYHEAL = Button(root,
                        text=f"Heal \n (Costs: {command.ShopHealPrice}g)",
                        width=20,
                        height=5,
                        command=lambda: [
                            healbuttonsshow(),
                            shopbuttonshide()
                        ],
                        bg="lightyellow"
                        )
B_SHOP_INFO = Button(root,
                     text="Info",
                     width=20,
                     height=5,
                     command=lambda: [
                         shopbuttonshide(),
                         infobuttonsshow(),
                         command_tk.changetext("Welcome to A Battler's Dream! The game is simple: Fight other battlers and level up! You can purchase upgrades in the shop! Have fun!", ScreenText)
                     ],
                     bg="lightgrey"
                     )
B_SHOP_RETURN = Button(root,
                       text="Leave",
                       width=20,
                       height=5,
                       command=lambda: [
                           shopbuttonshide(),
                           battlebuttonsshow(),
                           command_tk.changetext(command_tk.selected, ScreenText)
                       ],
                       bg="pink"
                       )

B_SHOP_BUYDAMAGE_CONFIRM = Button(root,
                                  text=f"Confirm \n (Costs: {command.ShopUpgradePrice}g)",
                                  width=40,
                                  height=5,
                                  command=lambda: [
                                      buydamage()
                                  ],
                                  bg="lightyellow"
                                  )

B_SHOP_BUYDAMAGE_DENY = Button(root,
                                  text="Deny",
                                  width=40,
                                  height=5,
                                  command=lambda: [
                                      damagebuttonshide(),
                                      shopbuttonsshow()
                                  ],
                                  bg="pink"
                                  )

B_SHOP_BUYHEAL_CONFIRM = Button(root,
                                  text=f"Confirm \n (Costs: {command.ShopHealPrice}g)",
                                  width=40,
                                  height=5,
                                  command=lambda: [
                                      buyheal()
                                  ],
                                  bg="lightyellow"
                                  )

B_SHOP_BUYHEAL_DENY = Button(root,
                                  text="Deny",
                                  width=40,
                                  height=5,
                                  command=lambda: [
                                      healbuttonshide(),
                                      shopbuttonsshow()
                                  ],
                                  bg="pink"
                                  )

B_INFO_BACK = Button(root,
                     text="Go Back",
                     width=80,
                     height=5,
                     command=lambda: [
                         infobuttonshide(),
                         battlebuttonsshow(),
                         command_tk.changetext(command_tk.selected, ScreenText)
                     ]
                     )

EMERGENCY_QUIT = Button(root, 
                        text="Force Quit",
                        width=10,
                        height=1,
                        command=lambda: [
                            command_tk.shutDown(root)
                        ],
                        bg="red",
                        fg="white"
                        )


B1.place(x=15, y=500)
B2.place(x=305, y=500)
EMERGENCY_QUIT.place(x=0, y=0)
ScreenText.place(relx=0.5, rely=0.5, anchor="center")


root.mainloop()