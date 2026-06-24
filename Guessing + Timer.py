I = 10
while I > -1:
    print(I)
    I = I - 1
print("Blast Off")
secret_number = 4

guess = None
while guess != secret_number:
    guess = int(input("Guess My Number! "))
    if guess > secret_number:
        print("Too High")
    elif guess < secret_number:
        print("Too Low")
    else:
        print("You guessed it!")