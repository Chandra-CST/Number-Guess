import random 
print("Welcome to the Number Guessing Game!")

secret_number = random.randint(1, 100)
# attempts counter
attempts = 0
while True:
    guess = int(input("Enter your guess (1 to 100): "))
    attempts += 1   # increases every time a user guesses

    if guess == secret_number:
        print(f"🎉 You got it! The number was {secret_number}.")
        print(f"It took you {attempts} tries.")
        break   # stops the loop if the guess is correct
    elif guess < secret_number:
        print("Too low, try again!")
    else:
        print("Too high, try again!")