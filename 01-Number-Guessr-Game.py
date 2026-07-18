import random

random_number = random.randint(1, 100)

user_guess = int(input("enter your guess : "))
found = False

while not found :
    if  user_guess == random_number:
        print("you guessed right")
        found = True
    elif user_guess < random_number:
        print("your guess is too low")
        user_guess = int(input("enter your guess : "))
    elif user_guess > random_number:
        print("your guess is too high")
        user_guess = int(input("enter your guess : "))


