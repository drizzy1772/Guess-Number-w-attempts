





#youtuber = "Kylie"

#print("subscribe to " + youtuber)
#print("subscirbe to {}".format(youtuber))
#print(f"subscribe to {youtuber}")

#adj = input("Adjective: ")
#verb1 = input("Verb: ")
#verb2 = input("Verb: ")
#famous_person = input("Famous person: ")
#madlib = f"Computer sproggraming is so {adj}! It makes me so exitd all the time beacesue \
#I love to {verb1}. Stay hydrated and {verb2} like u are {famous_person}"

#print(madlib)


import random

def guess_with_attempts(x, max_attempts=8):
    number = random.randint(1, x)
    print(f"U must guess number from 1 to {x} and ur tries are {max_attempts}")

    for attempt in range(1, max_attempts, + 1):
        guess = int(input(f"Ur tries are {attempt}. ur answirr - > "))

        if guess < number:
            print("So small")
        elif guess > number:
            print("so big")
        else:
            print(f"Hurrayyy u  guessed {number} and ur tries are {attempt}")
            break
    else:
        print(f"U didnt guessed! a number was {number}")
    
guess_with_attempts(10)
