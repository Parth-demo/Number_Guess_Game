
import random
import tkinter as tk
from tkinter import messagebox

# Game variables
guess = 0
attempts = 0
max_range = 100
game_over = False

# Start game
def start_game():
    global guess, attempts, max_range, game_over

    mode = mode_var.get()

    if mode == "E":
        attempts = 3
        max_range = 50
    else:
        attempts = 5
        max_range = 100

    guess = random.randint(1, max_range)
    game_over = False

    attempts_label.config(text=f"Attempts Remaining: {attempts}")
    feedback_label.config(
        text=f"Guess a number between 1 and {max_range}",
        fg="white"
    )

    guess_entry.delete(0, tk.END)
    guess_entry.config(state="normal")
    guess_button.config(state="normal")
    guess_entry.pack(pady=10)
    guess_button.pack(pady=10)


# Check user's guess
def check_guess():
    global attempts, game_over

    if game_over:
        return

    try:
        user_guess = int(guess_entry.get())
    except ValueError:
        feedback_label.config(
            text="Please enter a valid number!",
            fg="orange"
        )
        return

    if user_guess < 1 or user_guess > max_range:
        feedback_label.config(
            text=f"Enter a number between 1 and {max_range}",
            fg="orange"
        )
        return

    attempts -= 1
    attempts_label.config(text=f"Attempts Remaining: {attempts}")

    if user_guess < guess:
        feedback_label.config(text="Think Higher!", fg="cyan")

    elif user_guess > guess:
        feedback_label.config(text="Think Lower!", fg="cyan")

    else:
        feedback_label.config(
            text="YAH! You guessed it right!",
            fg="lime"
        )
        game_over = True
        guess_button.config(state="disabled")
        guess_entry.config(state="disabled")
        messagebox.showinfo("Congratulations!", "You Won!")
        return

    if attempts == 0:
        game_over = True
        feedback_label.config(
            text=f"Game Over! The number was {guess}",
            fg="red"
        )
        guess_button.config(state="disabled")
        guess_entry.config(state="disabled")


# GUI Window
root = tk.Tk()
root.title("Guess The Number")
root.geometry("450x400")
root.config(bg="#202A44")
root.resizable(False, False)

# Title
title_label = tk.Label(
    root,
    text="GUESS THE NUMBER",
    font=("Arial", 22, "bold"),
    bg="#202A44",
    fg="white"
)
title_label.pack(pady=20)

# Mode selection
mode_var = tk.StringVar(value="H")

mode_frame = tk.Frame(root, bg="#202A44")
mode_frame.pack(pady=10)

tk.Label(
    mode_frame,
    text="Select Mode:",
    font=("Arial", 12),
    bg="#202A44",
    fg="white"
).pack(side="left", padx=10)

tk.Radiobutton(
    mode_frame,
    text="Easy",
    variable=mode_var,
    value="E",
    bg="#202A44",
    fg="white",
    selectcolor="#202A44"
).pack(side="left")

tk.Radiobutton(
    mode_frame,
    text="Hard",
    variable=mode_var,
    value="H",
    bg="#202A44",
    fg="white",
    selectcolor="#202A44"
).pack(side="left")

# Attempts counter
attempts_label = tk.Label(
    root,
    text="Attempts Remaining: 5",
    font=("Arial", 12, "bold"),
    bg="#202A44",
    fg="yellow"
)
attempts_label.pack(pady=15)

# Feedback
feedback_label = tk.Label(
    root,
    text="Choose mode and click Start Game",
    font=("Arial", 12),
    bg="#202A44",
    fg="white"
)
feedback_label.pack(pady=10)

# Number input
guess_entry = tk.Entry(
    root,
    font=("Arial", 16),
    justify="center",
    width=15
)
guess_entry.pack(pady=10)

# Guess button
guess_button = tk.Button(
    root,
    text="GUESS",
    font=("Arial", 12, "bold"),
    bg="#00A8FF",
    fg="white",
    width=15,
    command=check_guess
)
guess_button.pack(pady=10)

# Start / Restart button
restart_button = tk.Button(
    root,
    text="Start / Restart Game",
    font=("Arial", 11),
    command=start_game
)
restart_button.pack(pady=10)

guess_entry.pack_forget()
guess_button.pack_forget()
root.mainloop()
