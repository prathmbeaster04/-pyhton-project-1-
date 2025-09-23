import random #The random module lets us generate random numbers (like simulating dice rolls).
while True:
    choice=input("roll dice ?(y/n):").lower() # .lower will convert upper case into lower 
    if choice=="y":
        die1= random.randint(1,6) #prints random no from 1 to 6
        die2= random.randint(1,6)
        print(f'({die1},{die2})')
    elif choice=="n":
        print("thanks for playing!")
        break
    else:
        print("invalid chocie!")


