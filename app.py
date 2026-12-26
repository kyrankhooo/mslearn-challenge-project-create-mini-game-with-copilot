import random


OPTIONS = ("rock", "paper", "scissors")
WINNING_MOVES = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}


def get_player_choice():
    while True:
        choice = input(
            "Choose rock, paper, or scissors (or type quit to leave): "
        ).strip().lower()
        if choice in ("quit", "q"):
            return None
        if choice in OPTIONS:
            return choice
        print("Invalid option. Please enter rock, paper, or scissors.")


def play_round():
    player_choice = get_player_choice()
    if player_choice is None:
        return None

    computer_choice = random.choice(OPTIONS)

    print(f"You chose {player_choice}; the computer chose {computer_choice}.")

    if player_choice == computer_choice:
        print("It's a tie!")
        return 0
    if WINNING_MOVES[player_choice] == computer_choice:
        print("You won this round!")
        return 1

    print("You lost this round.")
    return -1


def main():
    player_score = 0
    computer_score = 0

    print("Rock, Paper, Scissors")
    while True:
        result = play_round()
        if result is None:
            break
        if result == 1:
            player_score += 1
        elif result == -1:
            computer_score += 1

        continue_game = False
        while True:
            play_again = input(
                "Play again? (yes/no, or quit to leave): "
            ).strip().lower()
            if play_again in ("yes", "y"):
                continue_game = True
                break
            if play_again in ("no", "n", "quit", "q"):
                break
            print("Please enter yes or no.")
        if not continue_game:
            break

    print(
        f"Final score — You: {player_score}, "
        f"Computer: {computer_score}"
    )


if __name__ == "__main__":
    main()