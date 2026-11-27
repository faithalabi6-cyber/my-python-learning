secret_number = 7
running = True
while running:
    guess = int(input("Enter a number: "))
    if guess == secret_number:
        print("Correct, you guessed it!")
        running = False
    elif guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
