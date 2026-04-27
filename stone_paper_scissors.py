import random

choices = ["stone", "paper", "scissors"]

def get_computer_choice():
    return random.choice(choices)


def find_winner(user, computer):
    if user == computer:
        return "It's a Tie!"

    elif (
        (user == "stone" and computer == "scissors") or
        (user == "paper" and computer == "stone") or
        (user == "scissors" and computer == "paper")
    ):
        return "You Win!"

    else:
        return "Computer Wins!"


def play_game():
    print("\n--- Stone Paper Scissors Game ---")

    user_choice = input("Enter stone / paper / scissors: ").lower()

    if user_choice not in choices:
        print("Invalid Choice!")
        return

    computer_choice = get_computer_choice()

    print("Computer chose:", computer_choice)

    result = find_winner(user_choice, computer_choice)

    print(result)
    choice = input("Enter your choice: ")
