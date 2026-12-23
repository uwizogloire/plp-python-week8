# Final Project: Personal Mini-Toolkit

## What the toolkit does

The Personal Mini-Toolkit is a menu-driven Python program with three tools:

- **To-Do List:** Add tasks, view the current list, and remove the most recently added task.
- **Simple Calculator:** Add, subtract, multiply, and divide two numbers, with checks for invalid numbers and division by zero.
- **Number Guessing Game:** Guess a randomly selected number from 1 to 10, with hints until the correct answer is entered.

The main menu keeps returning after each tool and handles invalid menu choices without crashing.

## Files

- `toolkit_plan.txt` — The project plan, tool descriptions, exact menu text, and Python concepts used.
- `toolkit.py` — The complete menu-driven program and its three tools.
- `screenshots/` — Folder reserved for the required screenshots of the menu and each tool.

## How to run

Make sure Python 3 is installed. Open a terminal in this repository folder and run:

```bash
python toolkit.py
```

On some systems, use `python3 toolkit.py` instead.

## Reflection

The hardest part was designing the menu so that each tool could finish and return control to the main program. The to-do list required careful handling because its contents change as tasks are added and removed. The longest bug to resolve was making sure invalid number input in the calculator and guessing game did not terminate the program. I used separate functions for each tool to keep the code organized and easier to read. Testing the menu also helped confirm that invalid choices are handled and the quit option ends the program cleanly. With one more week, I would add the ability to save tasks to a file so that the to-do list is still available after the program closes.
