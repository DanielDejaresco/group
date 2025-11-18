import random
print("Welcome to Rock-Paper-Scissors!")
rng = random.randint(1, 3)
userInput = input("Choose rock, paper, or scissors: ")

while userInput != "rock" and userInput != "paper" and userInput != "scissors":
    print("MISTYPED INPUT: TRY AGAIN")
    userInput = input("Choose rock, paper, or scissors: ")

if rng == 1:
    choice = "rock"
elif rng == 2:
    choice = "paper"
elif rng == 3:
    choice = "scissors"
print(f"Computer chose: {choice}")