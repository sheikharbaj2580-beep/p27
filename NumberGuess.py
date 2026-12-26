import random
# start = int(input("enter your start of range :-"))
# end = int(input("enter your end of range :-"))
# secret = random.randint(start,end)

# attemts = 0
# guess = None

# print(f"guess the number btw {start} to {end}")

# while guess != secret:
#     guess = int(input("enter your guessed number :-"))
#     attemts += 1
#     if guess < secret:
#         print("too law")
#     elif guess > secret:
#         print("too high")

# print("correct ! you guessed")
# print(f"you guessed in {attemts} attemts")


# score = 0
# guess = input("enter your answer in head or teal (h/t)")

# while guess == random.choice(['h', 't']):
#     score += 1
#     print("correct", score)
#     guess = input("head or tell??")
# print(f"wrong ! game over , final score : {score}" )







import random

print("=" * 40)
print("       NUMBER GUESSING GAME")
print("=" * 40)

while True:

    print("\nSelect Difficulty:")
    print("1. Easy   (1-50)   | 10 Attempts")
    print("2. Medium (1-100) | 7 Attempts")
    print("3. Hard   (1-200) | 5 Attempts")

    choice = input("\nEnter your choice (1/2/3): ")

    if choice == "1":
        start, end, max_attempts = 1, 50, 10

    elif choice == "2":
        start, end, max_attempts = 1, 100, 7

    elif choice == "3":
        start, end, max_attempts = 1, 200, 5

    else:
        print("Invalid choice! Try again.")
        continue

    secret = random.randint(start, end)
    attempts = 0
    won = False

    print(f"\nGuess the number between {start} and {end}")
    print(f"You have {max_attempts} attempts.")

    while attempts < max_attempts:

        try:
            guess = int(input("\nEnter your guess: "))

        except ValueError:
            print("Please enter a valid number!")
            continue

        if guess < start or guess > end:
            print(f"Enter a number between {start} and {end}!")
            continue

        attempts += 1

        if guess == secret:
            won = True
            print("\nCongratulations! You guessed it!")
            print(f"Correct Number: {secret}")
            print(f"Attempts Used: {attempts}")
            print(f"Score: {(max_attempts - attempts + 1) * 10}")
            break

        elif guess < secret:
            print("Too Low! Try a higher number.")

        else:
            print("Too High! Try a lower number.")

        print(f"Attempts Remaining: {max_attempts - attempts}")

    if not won:
        print("\nGame Over!")
        print(f"The correct number was: {secret}")
        print("Better luck next time!")

    replay = input("\nDo you want to play again? (yes/no): ").lower()

    if replay != "yes":
        print("\nThanks for playing!")
        print("See you next time!")
        break
