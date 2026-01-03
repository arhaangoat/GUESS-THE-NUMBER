import random

LEADERBOARD_FILE = "leaderboard.txt"


def load_leaderboard():
    leaderboard = []
    try:
        with open(LEADERBOARD_FILE, "r") as file:
            for line in file:
                name, score = line.strip().split(",")
                leaderboard.append((name, int(score)))
    except FileNotFoundError:
        pass
    return leaderboard


def save_leaderboard(leaderboard):
    with open(LEADERBOARD_FILE, "w") as file:
        for name, score in leaderboard:
            file.write(f"{name},{score}\n")


def show_leaderboard():
    leaderboard = load_leaderboard()

    if not leaderboard:
        print("\nNo scores yet.\n")
        return

    leaderboard.sort(key=lambda x: x[1], reverse=True)

    print("\n🏆 LEADERBOARD 🏆")
    for i, (name, score) in enumerate(leaderboard, start=1):
        print(f"{i}. {name} - {score} points")
    print()


def play_game():
    print("\nI'm thinking of a number between 1 and 100...")
    secret_number = random.randint(1, 100)

    attempts = 0
    score = 100

    while True:
        guess = input("Enter your guess: ")

        if not guess.isdigit():
            print("Please enter a number.")
            continue

        guess = int(guess)
        attempts += 1
        score -= 10

        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            print(f"\n🎉 Correct! You guessed it in {attempts} attempts.")
            break

        if score <= 0:
            print("\n😢 You ran out of points!")
            score = 0
            break

    print(f"Your final score: {score}")

    name = input("Enter your name: ")
    leaderboard = load_leaderboard()
    leaderboard.append((name, score))
    save_leaderboard(leaderboard)


def main():
    while True:
        print("\n=== Guess the Number Game ===")
        print("1. Play Game")
        print("2. View Leaderboard")
        print("3. Quit")

        choice = input("Choose an option: ")

        if choice == "1":
            play_game()
        elif choice == "2":
            show_leaderboard()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


main()


