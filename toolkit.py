import random


def show_menu():
    """Display the main toolkit menu."""
    print("\n=================================")
    print("       PERSONAL MINI-TOOLKIT")
    print("=================================")
    print("1. To-Do List")
    print("2. Simple Calculator")
    print("3. Number Guessing Game")
    print("4. Quit")


# Tool 1: Manage a task list that changes while the program is running.
def todo_list():
    tasks = []

    while True:
        print("\n--- To-Do List ---")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove the last task")
        print("4. Return to main menu")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            task = input("Enter a task: ").strip()
            if task:
                tasks.append(task)
                print(f"Added: {task}")
            else:
                print("A task cannot be empty.")
        elif choice == "2":
            if tasks:
                print("\nYour tasks:")
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")
            else:
                print("Your task list is empty.")
        elif choice == "3":
            if tasks:
                removed = tasks.pop()
                print(f"Removed: {removed}")
            else:
                print("There are no tasks to remove.")
        elif choice == "4":
            print("Returning to the main menu.")
            break
        else:
            print("Invalid option. Please choose a number from 1 to 4.")


# Tool 2: Calculate two numbers using the selected arithmetic operation.
def simple_calculator():
    print("\n--- Simple Calculator ---")

    try:
        first = float(input("Enter the first number: "))
        second = float(input("Enter the second number: "))
    except ValueError:
        print("Please enter valid numbers. Returning to the main menu.")
        return

    print("Choose an operation: +  -  *  /")
    operation = input("Operation: ").strip()

    if operation == "+":
        result = first + second
    elif operation == "-":
        result = first - second
    elif operation == "*":
        result = first * second
    elif operation == "/":
        if second == 0:
            print("Division by zero is not allowed.")
            return
        result = first / second
    else:
        print("Unknown operation. Please choose +, -, * or /.")
        return

    print(f"Result: {first:g} {operation} {second:g} = {result:g}")


# Tool 3: Keep asking until the user guesses the randomly selected number.
def number_guessing_game():
    secret_number = random.randint(1, 10)
    attempts = 0

    print("\n--- Number Guessing Game ---")
    print("I am thinking of a number between 1 and 10.")

    while True:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        attempts += 1

        if guess < 1 or guess > 10:
            print("Choose a number between 1 and 10.")
        elif guess < secret_number:
            print("Too low. Try again!")
        elif guess > secret_number:
            print("Too high. Try again!")
        else:
            print(f"Correct! You guessed it in {attempts} attempt(s).")
            break


def main():
    """Run the menu until the user chooses to quit."""
    print("Welcome to your Personal Mini-Toolkit!")

    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            todo_list()
        elif choice == "2":
            simple_calculator()
        elif choice == "3":
            number_guessing_game()
        elif choice == "4":
            print("Thank you for using the Personal Mini-Toolkit. Goodbye!")
            break
        else:
            print(f"'{choice}' is not a valid option. Please choose 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
