import random
playing = True 
number = str(random.randint (0,9))

print("I will generate a number between 0 to 9 ,and you have to guess one digit at a time")
print("The game ends when you get a hero!")
while playing :
    guess= input("Give me your best guess")
    if number==guess:
        print("You win the game")
        print("The number was",number)
        break 
    else:
        print("Your guess was not quite right, please try again")
