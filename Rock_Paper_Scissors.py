import random 

your_wins = 0
computer_wins = 0

Options = ["rock", "paper", "scissors"]

while True:
    your_input = input("choose rock, paper or scissors or type q for quiting: ").lower()

    if your_input == "q":
        break

    if your_input not in Options:
        print("please enter from given options")
        continue 

    random_choice = random.randint(0, 2)

    computer_choice = Options[random_choice]
    print(f"computer picked {computer_choice}.")

    if your_input == "rock" and computer_choice == "scissors":
        print("you won!")
        your_wins += 1

    elif your_input == "scissors" and computer_choice == "paper":
        print("you won!")
        your_wins += 1

    elif your_input == "paper" and computer_choice == "rock":
        print("you won!")
        your_wins += 1
    
    elif your_input == "paper" and computer_choice == "paper":
        print("Thats a draw")

    elif your_input == "rock" and computer_choice == "rock":
        print("Thats a draw")

    elif your_input == "scissors" and computer_choice == "scissors":
        print("Thats a draw")

    else:
        print("you lost!")
        computer_wins += 1


print(f"you won {your_wins} times!")
print(f"computer won {computer_wins} times!")

if your_wins == computer_wins:
    print("Draw!!!")

print("Goodbye! see you soon!")
