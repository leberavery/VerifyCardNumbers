# VerifyCardNumbers.py
# By Avery Leber
# August 21 2025
# Check the validity of a card number using the Luhn Algorithm.

# The Luhn Algorithm is as followed:
# 1. Moving from right to left, double every second digit, starting from the last digit. 
#    If doubling a digit results in a value > 9, subtract 9 from it (or sum its digits).
# 2. Sum all the resulting digits (including the ones that were not doubled).

def verify_card_number(card_number):
    sum_of_odd_digits = 0
    card_number_reversed = card_number[::-1] # Step 1: Move from right to left
    odd_digits = card_number_reversed[::2]

    # Step 1: Double every second digit:
    sum_of_even_digits = 0
    even_digits = card_number_reversed[1::2]
    for digit in even_digits:
        number = int(digit) * 2

        # Step 1: If doubling a digit results in a value > 9, subtract 9 from it (or sum its digits):
        if number >= 10:
            number = (number // 10) + (number % 10)

        # Step 2: Sum all the resulting digits (including the ones that were not doubled):
        sum_of_even_digits += number

    # Step 2: Sum all the resulting digits (including the ones that were not doubled):
    for digit in odd_digits:
        sum_of_odd_digits += int(digit)

    # Step 2: Sum all the resulting digits (including the ones that were not doubled):
    total = sum_of_odd_digits + sum_of_even_digits
    print(total)

    return total % 10 == 0 

def main():
    card_number = '17893729974'

    # Creates a translation table that maps '-' and ' ' to an empty string '':
    card_translation = str.maketrans({'-': '', ' ': ''}) 

    # Uses the translation table to remove all '-' and ' ' from card_number:
    translated_card_number = card_number.translate(card_translation)

    if verify_card_number(translated_card_number):
        print('VALID!')
    else:
        print('INVALID!')
