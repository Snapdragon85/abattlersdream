import time
import os
import random
import sys

import shop

PlayerMaxHealth = 10
PlayerHealth = 10
PlayerDamage = 10
PlayerGold = 0
AddedGold = 0

ShopUpgradePrice = 10
ShopHealPrice = 5

EnemyMaxHealth = 10
EnemyHealth = 10
EnemyDamage = 1
selected = "null"

def wait(n):
    time.sleep(n)


def name():
    global selected
    name_pool = ["Jared", "Nico", "Jay", "Chris", "Roy", "Scott", "Theodore",
                "Emma", "Alexia", "Naomi", "Molly", "Julie", "Hazel", "Sebastian",
                "Nathan", "Aarav", "Joseph", "Munem", "Jivin", "Vince", "Ayrown",
                "John", "Dan", "Dilan", "Joshua", "Zakir", "Vicky", "Wallace", "Phil", "Brian",
                "Benjamin"]
    selected = "Fighter", random.choice(name_pool), "Would Like to Battle!"    

def playerdamageturn():
    global EnemyHealth
    global PlayerDamage

    EnemyHealth -= PlayerDamage

def enemydamageturn():
    global PlayerHealth
    global EnemyDamage

    PlayerHealth -= EnemyDamage



def whatdonext():
    global EnemyHealth
    global PlayerDamage
    global EnemyMaxHealth
    global PlayerHealth
    global selected
    global AddedGold
    global ShopUpgradePrice
    global PlayerGold
    
    print("What will you do?")
    print("Enemy HP:", EnemyHealth, ". Your  HP:", PlayerHealth)
    print("1) FIGHT, 2) SHOP, 3) QUIT")
    choice = input(":")
    if choice == "1":

        EnemyHealth -= PlayerDamage
        print("Dealt", PlayerDamage, "Damage!")
        wait(1.5)
        if EnemyHealth <= 0:
            print("Battler", selected, "Defeated!")
            wait(1.5)
            AddedGold = ShopUpgradePrice * 0.7
            PlayerGold += AddedGold
            print("Recieved", AddedGold, "G")
            wait(1.5)
            clear()
            name()
            EnemyHealth = EnemyMaxHealth
            whatdonext()
        else:
            print("Battler", selected, "Dealt", EnemyDamage, "HP!")
            wait(1.5)
            PlayerHealth -= EnemyDamage
            if PlayerHealth <= 0:
                clear()
                print("GAME OVER")
                wait(5)
                print("u suck")
                sys.exit(0)
            whatdonext()
    elif choice == "2":
        shop.shop()
    elif choice == "3":
        print("Okay cya")
        wait(2)
    elif choice == "":
        wait(5)
        print("what")
        wait(2)
    elif choice == "Sjelter":
        clear()
        print("Sjelter?")
        wait(3)
    elif choice == "sjelter":
        clear()
        print("Sjelter?")
        wait(3)
    else:
        whatdonext()


def battle():
    print("Battle Started!")
    wait(2.5)
    name()
    whatdonext()

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')