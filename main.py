from menu import display_menu
from stone_paper_scissors import play_game


def main():
    while True:   # Infinite Loop
        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            play_game()

        elif choice == "2":
            print("Thank you for playing!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()