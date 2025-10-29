import random
#Generate a random number between 1 and 20
def jeu():
    number = random.randint(1,20)
    guess = None
    attempts = 0

    while guess != number:
        guess = int(input("Guess a number between 1 and 20: "))
        attempts += 1

        if guess == number:
            print(f"Congrats! You got it in {attempts} tries.")
        elif guess < number:
            print("Too low. Try a bigger number.")
        else:
            print("Too high. Try a smaller number.")
#Principal loop to replay
play = "yes"
while play.lower() == "yes":
    jeu()
    play = input("Play again? (yes/no): ")
