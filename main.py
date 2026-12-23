import random
player_score = 0
computer_score = 0
choices = ["rock", "paper", "scissors"]

while True:
    player = input("Choose rock, paper or scissors (or quit): ").lower()

    if player == "quit":
        break

    if player not in choices:
        print("Invalid choice! Try again.")
        continue

    computer = random.choice(choices)
    print("Computer chose:", computer)

    # Winner conditions go here
    if player == computer:
        print("It's a draw!")
    elif (player == "rock" and computer == "scissors") or (player == "paper" and computer == "rock") or (player == "scissors" and computer == "paper"):
        print("You win!")
        player_score += 1
    else:
        print("You lose!")
        computer_score += 1

print("Final Scores:")
print("Player:", player_score)
print("Computer:", computer_score)
if player_score > computer_score:
    print("Overall winner: You!")
elif computer_score > player_score:
    print("Overall winner: Computer!")
else:
    print("Overall result: Draw!")
