import random
guess_no=random.randint(1,50) #This is the secret number the player has to guess.
while True: #Starts an infinite loop that keeps running until the player guesses correctly (or program is stopped)
    try:
        guess=int(input("entred the guess no between 1 to 50:"))
        if guess<guess_no:
            print("too low")
        elif guess>guess_no:
            print("too high")
        else:
            print("you guessed right no well done ")
            break     
    except ValueError:
        print("enter valid no")