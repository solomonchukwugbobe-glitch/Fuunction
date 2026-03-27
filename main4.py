def start():
    print("You are on an Island")
    choice = input("Go LEFT or RIGHT: ").lower()

    if choice == "left":
        WaterPark()
    elif choice == "right":
        beach()
    else:
        print("Wrong choice ")
        start()

def WaterPark():
    print("You see a slide.")
    choice = input("Go the the slide or pool: ").lower()

    if choice == "slide":
        print("You drowed .Game over")
    else:
        print("You can slide safely. You Win.")

def beach():
    print("You see a Ocean.")
    choice = input("Go the the Ocean or Sand: ").lower()

    if choice == "Ocean":
        print("Shark attack .Game over")
    else:
        print("You can swim safely. You Win.")
start()