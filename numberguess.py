import random
randomnum = random.randint(1, 6)
number = int(input("Guess a number between 1 to 6: "))
if number == randomnum:
    print("You win")
else:
    print("You losse the number was", randomnum)