import random


print("===== Rock-Paper-Scissors Game =====")

user_score = 0
computer_score = 0
ties = 0

name = input("Enter your name here : ")
while True:

    print("""
    Winning Conditions:
    1. Paper vs Rock --> Paper
    2. Rock vs Scissors --> Rock
    3. Scissors vs Paper --> Scissors """)

    print("""
    Choices are :
    1. Rock
    2. Paper
    3. Scissors
        """)

    choice = int(input("Enter your choice 1-3 : "))
    print()
    while choice > 3 or choice < 1:
        choice = int(input("Invalid choice. Please enter a number between 1 and 3: "))

    if choice == 1:
        user_choice = "Rock"
    elif choice == 2:
        user_choice = "Paper"
    else:
        user_choice = "Scissors"

    print(f"{name} chose {user_choice}")

    print("Computer is making a choice...")
    computer = random.randint(1, 3)

    if computer == 1:
        computer_choice = "Rock"

    elif computer == 2:
        computer_choice = "Paper"

    else:
        computer_choice = "Scissors"

    print(f"Computer chose {computer_choice}")

    if((user_choice == "Paper" and computer_choice == "Rock") or (user_choice == "Rock" and computer_choice == "Paper")):
     print("Paper wins")
     result = "Paper"
    elif((user_choice == "Scissors" and computer_choice == "Rock") or (user_choice == "Rock" and computer_choice == "Scissors")):
        print("Rock wins")
        result = "Rock"

    elif(user_choice == computer_choice):
        print("It's a tie!")
        result = "Tie"
    else:
        print("Scissors wins")
        result = "Scissors"

    if result == "Tie":
        ties += 1
    elif result == user_choice:
        print(f"{name} wins!")
        user_score += 1
    elif result == computer_choice:
        print("Computer wins!")
        computer_score += 1

    print(f"\n{name}'s score: {user_score}")
    print(f"Computer's score: {computer_score}")
    print(f"Ties: {ties}")

    repeat = input("Do you want to play again? ")

    if repeat.lower() == "no":
        print("Thanks for playing!")
        break
