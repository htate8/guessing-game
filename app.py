# Insert your python code here
import random
from analyticskit import *
while True:
    secret_number = random.randint(1,10)
    guess = single_input('Guess a number between 1 and 10')
    if guess == secret_number:
        show_message('Result', 'You win! You guessed the correct number.')
    else:
        show_message('Result', f'You lose. The correct number was {secret_number}.')
    again = single_input('Would you like to play again? Enter y/n.')
    if again.lower() != 'y':
        break