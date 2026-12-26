import random

secret = random.randint(1, 10)
guess = None

while guess != secret:
    text = input("Guess 1-10: ")
    if not text.isdecimal():
        print("Enter a number.")
        continue
    guess = int(text)
    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")

print("Correct!")