import random

number = ''.join(random.sample('0123456789', 4))
str(number)

divider = "-----------------------------------------------"

print("Hi there!")
print(divider)
print("I've generated a random 4 digit number for you.")
print("Let's play a bulls and cows game.")
print('Type "quit" to exit the game.')
print(divider)
print("Enter a 4 digit number. Each number must be unique: ")
print(divider)

guessCount = 0

while True:
    guessCount += 1


    guess = input()

    if guess == "quit":
        print(f"You have quit the game.")
        print(f"The number was {number}")
        break
    if not guess.isdigit():
        print("Invalid input, please enter digits only.")
        continue
    if len(guess) != 4:
        print("Your guess must be exactly 4 digits.")
        continue
    if guess[0] == '0':
        print("Your guess must not start with 0.")
        continue

    bulls = 0
    cows = 0

    for i in range(4):
        if guess[i] == number[i]:
            bulls += 1

    cows = sum(d in number for d in guess) - bulls

    print(f"{bulls} bulls, {cows} cows")
    print(divider)

    if bulls == 4:
        print(f"Congratulations! You guessed the number {number} in {guessCount} guesses.")
        break