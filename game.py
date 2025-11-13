print("Welcome to Rock-Paper-Scissors!")

userInput = input("Choose rock, paper, or scissors: ")

while userInput != "rock" and userInput != "paper" and userInput != "scissors":
    print("MISTYPED INPUT: TRY AGAIN")
    userInput = input("Choose rock, paper, or scissors: ")