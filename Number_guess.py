import random

#Number guessing game
random_number = random.randint(1, 10)
welcome_msg = print('Welcome! Its now time to guess a number!!!')

def guess():
    count = 0 

    while True:
        try:
            guess = int(input('Enter a number between 1 and 10! '))
            count += 1

            if guess > random_number:
                print('Too high! Try lower this time!')

            elif guess < random_number:
                print('Too low! Aim higher this time!')

            else:
                print('Woahhhhh! You guessed it right, congrats!')

                print('Number of attempts:', count)
                break

        except ValueError:
            print('Please enter a valid number')


guess()