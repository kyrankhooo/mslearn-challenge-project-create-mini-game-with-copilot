# Challenge project - Build a minigame console app with GitHub Copilot

Starter and final code for the challenge project: "Challenge project - Build a minigame console app with GitHub Copilot". To check the solution, change the branch to **Solution**.

## Play Rock, Paper, Scissors

Run the game from the repository directory:

```bash
python app.py
```

Enter `rock`, `paper`, or `scissors` to play a round against the computer, which randomly chooses its move. Inputs are case-insensitive. Invalid moves are rejected with a message, and the game asks you to enter a valid move.

After each round, enter `yes` to play again or `no` to finish. You can also enter `quit` (or `q`) at the move or replay prompt to leave the game. The final player and computer scores are displayed when you finish. Tied rounds do not add a point to either score.