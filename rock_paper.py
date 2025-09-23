import random
choice=('r','s','p')
while True:
    user_choice=input('rock,scissors or paper?(r/p/s):').lower()
    if user_choice not in choice:
        print("invalid choice")
    computer_choice=random.choice(choice)
    print(f'you chose {user_choice}')
    print(f'Computer {computer_choice}')

    if user_choice == computer_choice:
        print('tie')
    elif (
    (user_choice =='r' and computer_choice =='s') or 
    (user_choice =='s' and computer_choice =='p') or 
    (user_choice =='p' and computer_choice =='r')):
        print('you win')
    else:
        print("you lose")
    
    should_continue=input('continue?(y/n):').lower()
    if should_continue =='n':
        break