import random 


ROCK = 1 
PAPER = 2 
SCISSORS = 3 

program_choice = random.randint(1,3)

print("""Options: 
1. Rock 
2. Paper 
3. Scissors""")
user_choice = int(input("Enter your choice: "))
# input verification 
if user_choice < 1 or user_choice > 3 : 
    print("Invalid option. Going with Rock")
    user_choice = ROCK 

# printing program choice 
if program_choice == ROCK: 
    print("Program: Rock")
elif program_choice == PAPER: 
    print("Program: Paper")
elif program_choice == SCISSORS: 
    print("Program: Scissors")

# print user choice 
if user_choice == ROCK: 
    print("User: Rock")
elif user_choice == PAPER: 
    print("User: Paper")
elif user_choice == SCISSORS: 
    print("Usere: Scissors")


# checking for tie condition 
if user_choice == program_choice: 
    print("It's a Tie..")
elif program_choice == ROCK: 
    if user_choice == PAPER: 
        print("Winner: User")
    elif user_choice == SCISSORS: 
        print("Winner: Program")
elif program_choice == PAPER: 
    if user_choice == ROCK: 
        print("Winner: Program")
    elif user_choice == SCISSORS: 
        print("Winner: User")
elif program_choice == SCISSORS: 
    if user_choice == ROCK: 
        print("Winner: User")
    elif user_choice == PAPER: 
        print("Winner: Program")
    