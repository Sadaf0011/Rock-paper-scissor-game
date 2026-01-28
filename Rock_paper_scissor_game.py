import random
choice = ('rock', 'paper', 'scissor')
Computer_choice= random.choice(choice)

while True:
    user_choice = input("choose any:")
    if user_choice == Computer_choice:
        print("tie")

    elif Computer_choice == 'rock' :
        print("computer choice : rock")
        if user_choice == 'paper':
            print("you lost")
        if user_choice == 'scissor':
            print("you won")

    elif Computer_choice == 'Paper' :
        print("computer choice : Paper")
        if user_choice == 'rock':
            print("you won")
        if user_choice == 'scissor':
            print("you loss")

    elif Computer_choice == 'scissor' :
        print("computer choice : scissor")
        if user_choice == 'rock':
            print("you won")
        if user_choice == 'paper':
            print("you loss")
    should_continue = input("Do you want to play again?(y/n):")

    if should_continue == 'y':
        continue
    else:
        print("Goodbye, see you soon")
        break


