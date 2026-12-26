import tkinter as tk
from tkinter import ttk
import random

# Game variables
secret = 0
attempts = 0
max_attempts = 0
score = 0
game_over = True


# Start Game
def start_game():

    global secret, attempts, max_attempts, game_over, score

    difficulty = level.get()

    if difficulty == "Easy":
        start, end, max_attempts = 1, 50, 10

    elif difficulty == "Medium":
        start, end, max_attempts = 1, 100, 7

    else:
        start, end, max_attempts = 1, 200, 5

    secret = random.randint(start, end)

    attempts = 0
    score = 0
    game_over = False

    guess_entry.config(state="normal")
    submit_btn.config(state="normal")

    guess_entry.delete(0, tk.END)

    range_label.config(text=f"Guess a number between {start} and {end}")

    status_label.config(text="Game Started! Make your first guess.", fg="#38BDF8")

    attempts_label.config(text=f"Attempts: 0 / {max_attempts}")
    score_label.config(text="Score: 0")


# Check Guess
def check_guess(event=None):

    global attempts, score, game_over

    if game_over:
        return

    try:
        guess = int(guess_entry.get())

    except ValueError:
        status_label.config(text="Please enter a valid number!", fg="#F87171")
        return

    if guess < 1 or guess > 200:
        status_label.config(text="Enter a number between 1 and 200!", fg="#F87171")
        return

    attempts += 1

    if guess == secret:

        score = (max_attempts - attempts + 1) * 10

        status_label.config(
            text=f"🎉 Congratulations! Correct Guess!",
            fg="#4ADE80"
        )

        score_label.config(text=f"Score: {score}")

        game_over = True

    elif guess < secret:

        status_label.config(text="Too Low! Try a higher number.", fg="#FBBF24")

    else:

        status_label.config(text="Too High! Try a lower number.", fg="#FBBF24")

    attempts_label.config(text=f"Attempts: {attempts} / {max_attempts}")

    guess_entry.delete(0, tk.END)

    if attempts == max_attempts and game_over == False:

        status_label.config(
            text=f"Game Over! Number was {secret}",
            fg="#F87171"
        )

        game_over = True

    if game_over:
        guess_entry.config(state="disabled")
        submit_btn.config(state="disabled")


# Reset Game
def reset_game():

    global game_over

    game_over = True

    guess_entry.delete(0, tk.END)
    guess_entry.config(state="disabled")

    submit_btn.config(state="disabled")

    status_label.config(text="Select difficulty and start a new game.", fg="#94A3B8")

    attempts_label.config(text="Attempts: 0")
    score_label.config(text="Score: 0")

    range_label.config(text="Your number range will appear here.")


# Main Window
root = tk.Tk()

root.title("Number Guessing Game")
root.geometry("500x600")
root.resizable(False, False)
root.configure(bg="#0F172A")


# Heading
title = tk.Label(
    root,
    text="NUMBER GUESSING GAME",
    font=("Arial", 22, "bold"),
    bg="#0F172A",
    fg="#38BDF8"
)

title.pack(pady=25)


# Subtitle
subtitle = tk.Label(
    root,
    text="Can you guess the secret number?",
    font=("Arial", 11),
    bg="#0F172A",
    fg="#CBD5E1"
)

subtitle.pack(pady=5)


# Difficulty Selection
level_label = tk.Label(
    root,
    text="Select Difficulty",
    font=("Arial", 12, "bold"),
    bg="#0F172A",
    fg="white"
)

level_label.pack(pady=(25, 5))


level = tk.StringVar(value="Easy")

difficulty_menu = ttk.Combobox(
    root,
    textvariable=level,
    values=["Easy", "Medium", "Hard"],
    state="readonly",
    width=18,
    font=("Arial", 12)
)

difficulty_menu.pack(pady=5)


# Start Button
start_btn = tk.Button(
    root,
    text="START GAME",
    font=("Arial", 11, "bold"),
    bg="#2563EB",
    fg="white",
    activebackground="#1D4ED8",
    width=18,
    cursor="hand2",
    command=start_game
)

start_btn.pack(pady=15)


# Range Label
range_label = tk.Label(
    root,
    text="Your number range will appear here.",
    font=("Arial", 11),
    bg="#0F172A",
    fg="#94A3B8"
)

range_label.pack(pady=15)


# Guess Input
guess_entry = tk.Entry(
    root,
    font=("Arial", 16),
    justify="center",
    width=15,
    bg="#1E293B",
    fg="white",
    insertbackground="white",
    state="disabled"
)

guess_entry.pack(pady=10)


# Submit Button
submit_btn = tk.Button(
    root,
    text="SUBMIT GUESS",
    font=("Arial", 11, "bold"),
    bg="#059669",
    fg="white",
    width=18,
    cursor="hand2",
    command=check_guess,
    state="disabled"
)

submit_btn.pack(pady=10)


# Enter Key Support
guess_entry.bind("<Return>", check_guess)


# Status Message
status_label = tk.Label(
    root,
    text="Select difficulty and start the game.",
    font=("Arial", 11, "bold"),
    bg="#0F172A",
    fg="#94A3B8"
)

status_label.pack(pady=20)


# Score and Attempts
score_label = tk.Label(
    root,
    text="Score: 0",
    font=("Arial", 13, "bold"),
    bg="#0F172A",
    fg="#4ADE80"
)

score_label.pack(pady=5)


attempts_label = tk.Label(
    root,
    text="Attempts: 0",
    font=("Arial", 13, "bold"),
    bg="#0F172A",
    fg="#38BDF8"
)

attempts_label.pack(pady=5)


# Restart Button
restart_btn = tk.Button(
    root,
    text="RESTART GAME",
    font=("Arial", 11, "bold"),
    bg="#DC2626",
    fg="white",
    width=18,
    cursor="hand2",
    command=reset_game
)

restart_btn.pack(pady=25)


# Footer
footer = tk.Label(
    root,
    text="Developed using Python & Tkinter",
    font=("Arial", 9),
    bg="#0F172A",
    fg="#64748B"
)

footer.pack(side="bottom", pady=12)


# Run Application
root.mainloop()