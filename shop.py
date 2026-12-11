import command

#Hello Reviewer! If you're wondering what this code is, this is the part of the code that was dedicated
#to the shop part of the non graphical version of this project!

#For context, this whole game started as a terminal game, one that you can play in the command prompt.
#Since then, it has now became graphical, and now that it is graphical, I wanted to preserver some old code.
#command.py is similar, it has lines of code that were never used and wont be used in the final version.
#So if you were wondering on what this is, don't worry, its just my laziness not wanting to delete this file.
#Nothing in this file was truly needed in the final graphics version

#Happy Battling!
#Snapdragon85


def shop():
    
    global PlayerGold
    global PlayerMaxHealth
    global ShopUpgradePrice
    global ShopHealPrice
    global PlayerDamage
    global EnemyDamage
    global EnemyMaxHealth
    global PlayerHealth

    print("Welcome to the SHOP! Gold:", command.PlayerGold, "G")
    print("1) UPGRADE, 2) HEAL, 3) EXIT")
    shopChoice = input(":")
    if shopChoice == "1":
        print("COST:", command.ShopUpgradePrice, "G")
        spend = input("PROCEED?(y/n)")
        if spend == "n":
            shop()
        if spend == "y":
            if command.PlayerGold == 0:
                print("No GOLD")
                command.wait(2)
                command.whatdonext()
            if command.PlayerGold < command.ShopUpgradePrice:
                print("Not Enough Gold!")
            if command.PlayerGold >= command.ShopUpgradePrice:
                print("A deals a deal!")
                command.PlayerGold -= command.ShopUpgradePrice
                command.wait(1)
                command.PlayerDamage += 2
                command.PlayerMaxHealth + 5
                command.EnemyMaxHealth += 5
                command.EnemyDamage += 2
                command.ShopUpgradePrice += 5
                print("Damage increased to ", command.PlayerDamage)
                print("Health Increased to ", command.PlayerMaxHealth)
                command.wait(1.5)
                command.whatdonext()
        
    if shopChoice == "2":
        print("COST:", command.ShopHealPrice, "G")
        spend = input("PROCEED?(y/n)")
        if spend == "n":
            shop()
        if spend == "y":
            if command.PlayerGold == 0:
                print("No GOLD")
                command.wait(2)
                command.whatdonext()
            if command.PlayerGold < command.ShopHealPrice:
                print("Not Enoguh Gold!")
            if command.PlayerGold >= command.ShopHealPrice:
                print("A deals a deal!")
                command.PlayerGold -= command.ShopHealPrice
                command.PlayerHealth = command.PlayerMaxHealth
                command.wait(1)
                command.whatdonext()
    if shopChoice == "3":
        command.whatdonext()