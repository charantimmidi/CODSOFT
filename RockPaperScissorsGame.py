import random

choices = ["rock", "paper", "scissors"]

def play():
    user_score = 0
    comp_score = 0
    while True:
        user = input("Choose rock, paper, or scissors: ").lower().strip()
        if user not in choices:
            print("Invalid choice.")
            continue
        comp = random.choice(choices)
        print("You:", user)
        print("Computer:", comp)
        if user == comp:
            print("It's a tie.")
        elif (user == "rock" and comp == "scissors") or \
             (user == "scissors" and comp == "paper") or \
             (user == "paper" and comp == "rock"):
            print("You win!")
            user_score += 1
        else:
            print("You lose!")
            comp_score += 1
        print(f"Score -> You: {user_score}, Computer: {comp_score}")
        again = input("Play again? (y/n): ").lower().strip()
        if again != 'y':
            break

play()
