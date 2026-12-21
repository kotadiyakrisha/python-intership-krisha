import random
secret = random.randint(1,20)
for attempt in range(5):
    guess = int(input("Guess a number(1-20): "))
    if guess == secret:
        print("Correct! You won!")
        break
    elif guess > secret:
        print("Too high!")
    else:
        print("Too low!")
else:
    print(f"Game over! The number was {secret}")