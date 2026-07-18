import random

rps = ["rock", "paper", "scissors"]

win = 0
lose = 0
draw = 0
i = 0

print("Best of three!")

while True:
    play = input("Rock Paper Scissors : ").lower()
    opponent_choice = random.choice(rps)

    print(f"opponent : {opponent_choice} yours : {play}")

    if (
        (play == "scissors" and opponent_choice == "paper")
        or (play == "rock" and opponent_choice == "scissors")
        or (play == "paper" and opponent_choice == "rock")
    ):
        win += 1
    elif play == opponent_choice:
        draw += 1
    else:
        lose += 1

    i += 1

    # Stop conditions
    if i == 3 or win == 2 or lose == 2:
        break

if win > lose:
    print("you are the winner!")
elif win == lose:
    print("its a draw")
else:
    print("sadly you lost :(")