import random 

number = random.randint(1,100)
num_attempts = 7 
guess = None 

while number != guess: 
    guess = int(input("Enter your guess: "))
    if guess < number: 
        print("Too small...")
    elif guess > number: 
        print("Too large...")
    num_attempts -= 1 
    if num_attempts == 0: 
        break 
else: 
    print("Correct Guess..")
    print(f"You have guessed it in {num_attempts} attempts..")

if num_attempts == 0: 
    print(f"Out of attempts. Number: {number}")