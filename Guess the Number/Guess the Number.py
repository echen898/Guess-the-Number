import random

def user_guess_game(x):
    random_number = random.randint(1, x)
    guess = None

    while guess != random_number:
        guess = int(input(f'Guess a number between 1 and {x}: '))

        if guess < random_number:
            print('Sorry, guess again. Too low.')
        elif guess > random_number:
            print('Sorry, guess again. Too high.')

    print(f'Yay, congrats! You guessed the number {random_number} correctly!')


def computer_guess_game(x):
    low = 1
    high = x
    feedback = ''

    while feedback != 'c':
        if low != high:
            guess = random.randint(low, high)
        else:
            guess = low

        feedback = input(
            f'Is {guess} too high (H), too low (L), or correct (C)? '
        ).lower()

        if feedback == 'h':
            high = guess - 1
        elif feedback == 'l':
            low = guess + 1

    print(f'Yay! The computer guessed your number, {guess}, correctly!')


# ---- main program ----
while True:
    choice = input(
        'Do you want to guess the number (y) or should the computer guess (c)? '
    ).lower()

    if choice == 'y':
        user_guess_game(10)
    elif choice == 'c':
        computer_guess_game(50)
    else:
        print('Invalid choice.')
        continue

    play_again = input('Do you want to play again? (y/n): ').lower()
    if play_again != 'y':
        print('Thanks for playing!')
        break









#import random

# def user_guess_game(x):
#     random_number = random.randint(1, x)
#     guess = None

#     while guess != random_number:
#         guess = int(input(f'Guess a number between 1 and {x}: '))

#         if guess < random_number:
#             print('Sorry, guess again. Too low.')
#         elif guess > random_number:
#             print('Sorry, guess again. Too high.')

#     print(f'Yay, congrats! You guessed the number {random_number} correctly!')


# def computer_guess_game(x):
#     low = 1
#     high = x
#     feedback = ''

#     while feedback != 'c':
#         if low != high:
#             guess = random.randint(low, high)
#         else:
#             guess = low

#         feedback = input(
#             f'Is {guess} too high (H), too low (L), or correct (C)? '
#         ).lower()

#         if feedback == 'h':
#             high = guess - 1
#         elif feedback == 'l':
#             low = guess + 1

#     print(f'Yay! The computer guessed your number, {guess}, correctly!')


# # ---- main program ----
# choice = input('Do you want to guess the number? (y/n): ').lower()

# if choice == 'y':
#     user_guess_game(10)
# elif choice == 'n':
#     computer_guess_game(50)
# else:
#     print('Invalid choice. Please enter y or n.')







# Guess the Number (Computer)

# import random

# def guess(x):
#     random_number = random.randint(1,x)
#     guess = 0
#     while guess != random_number:
#         guess = int(input(f'Guess a number between 1 and {x}: '))
#         if guess < random_number:
#             print('Sorry, guess again. Too low.')
#         elif guess > random_number:
#             print('Sorry guess again. Too high')
#     print(f'Yay, congrats! You have guessed the number {random_number} corrrectly.')

# guess(10)




# Guess the Number (User)

# def computer_guess(x):
#     low = 1
#     high = x
#     feedback = ''
#     while feedback != 'c':
#         if low != high:
#             guess = random.randint(low, high)
#         else: 
#             guess = low #could also be high b/c low = high
#         feedback = input(f'Is {guess} too high (H), too low (L), or correct (C)? ').lower()
#         if feedback == 'h':
#             high = guess - 1
#         elif feedback == 'l':
#             low = guess + 1
#     print(f'Yay! The computer has guess your number, {guess}, correctly.')

# computer_guess(50)