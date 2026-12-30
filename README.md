# Guess the Number Game

A simple number-guessing game built with Python and Tkinter. It includes a basic graphical user interface (GUI), two difficulty modes, attempt tracking, hints, and a restart option.
Features
- Easy mode: Guess a number between 1 and 50 with 3 attempts.
- Hard mode: Guess a number between 1 and 100 with 5 attempts.
- Hints: The game tells you to guess higher or lower.
- Attempt counter: Displays how many attempts remain.
- Input validation: Prompts you to enter a valid integer within the selected range.
- Win and lose messages: Shows feedback when you guess correctly or run out of attempts.
- Restart: Start a new game without closing the application.
- GUI: Uses Tkinter instead of console input and output.
Requirements
- Python 3
- Tkinter (usually included with standard Python installations)
No third-party packages are required.
How to Run
1. Make sure Python 3 is installed.
2. Save the game code in a file, for example Number_guess_game.py.
3. Open a terminal or command prompt in the file's directory.
4. Run:
  $ python Number_guess_game.py
On some Windows installations, you may need:
  $ py guess_the_number.py



How to Play
1. Launch the application.
2. Choose Easy or Hard mode.
3. Click Start / Restart Game.
4. Enter a number in the input box.
5. Click Guess.
6. Follow the hint:
   - Think Higher! — the secret number is greater than your guess.
   - Think Lower! — the secret number is less than your guess.
7. Guess correctly before your attempts run out to win.
  
Game Rules:
- Modes : Easy / Hard
   - Easy Mode - 3 attempts for 1-50 numbers range
   - Hard Mode - 5 attempts for 1-100 numbers range

The secret number is randomly selected at the start of each game.

Project Concepts
This project practices beginner Python concepts, including:
- Variables and global state
- random.randint() for random number generation
- Conditional statements (if, elif, else)
- Functions
- Input validation and try/except
- Tkinter widgets such as Label, Entry, Button, and Radiobutton
- Event-driven programming using button callbacks
- Updating widgets dynamically with .config()

Possible Future Improvements
- Add a timer or score system.
- Add keyboard support (press Enter to submit a guess).
- Show a history of previous guesses.
- Improve the layout and visual styling.
- Separate the game logic and GUI into different modules.

License
This project is intended for learning and personal use. Add a license file if you plan to distribute it publicly.
