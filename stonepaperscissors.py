import random

# ----------- Stone Paper Scissors -----------
def stone_paper_scissors():
    print("\n--- Stone Paper Scissors ---")
    choices = ["stone", "paper", "scissors"]

    user = input("Enter stone/paper/scissors: ").lower()
    comp = random.choice(choices)

    print("Computer chose:", comp)

    if user == comp:
        print("Draw!")
    elif (user == "stone" and comp == "scissors") or \
         (user == "paper" and comp == "stone") or \
         (user == "scissors" and comp == "paper"):
        print("You Win!")
    else:
        print("Computer Wins!")

# ----------- Dice Game -----------
def dice_game():
    print("\n--- Dice Game ---")

    user = random.randint(1, 6)
    comp = random.randint(1, 6)

    print("You rolled:", user)
    print("Computer rolled:", comp)

    if user > comp:
        print("You Win!")
    elif user < comp:
        print("Computer Wins!")
    else:
        print("Draw!")

# ----------- Main Menu -----------
while True:
    print("\n===== GAME MENU =====")
    print("1. Stone Paper Scissors")
    print("2. Dice Game")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        stone_paper_scissors()
    elif choice == "2":
        dice_game()
    elif choice == "3":
        print("Thank you for playing!")
        break
    else:
        print("Invalid choice")