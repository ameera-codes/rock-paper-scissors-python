import random

def get_choices():
    player_choice = input("Enter a choice:(rock/paper/scissor)")
    options = ["rock", "paper", "scissors"]
    computer_choice = random.choice(options)
    choices = {"player":player_choice,"computer":computer_choice}
    return choices



# print(choices)

def check_win(player,computer):
    print(f"you choose {player} and computer choose {computer}")
    if player == computer:
        print("Its a Tie.")
    elif player == "rock":
        if computer == "paper":
            print("Paper covers rock. You lose.")
        else:
            print("Rock smashes scissors. You win!")
    elif player == "paper":
        if computer == "scissors":
            print("scissors cuts paper. You lose.")
        else:
            print("paper covers rock. You win!")
    elif player == "scissors":
        if computer == "paper":
            print("Scissors cuts paper. You Win!")
        else:
            print("Rock smashes scissors. You lose")

choices = get_choices()
results = check_win(choices["player"],choices["computer"])
print (results)