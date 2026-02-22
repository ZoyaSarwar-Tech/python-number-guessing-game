import random
num=random.randint(1,100)
guess=0
while guess != num:
    guess = int(input("Guess a number between 1 and 100: "))
    if guess < num:
        print("Smaller num, try bigger one")
    elif guess>num:
        print("Larger num, try smaller one")

print("Congratulations, you guessed the number")

