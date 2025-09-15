# TODO
from cs50 import get_string


def main():
    # First the code gets the credit card number
    number = get_string("Number: ")
    # The sumCard variable will check the credit card with Luhn's Algorithm
    sumCard = 0
    # The doubleDigit is a variable for storing the double digit values that are multiplied by 2
    doubleDigit = ""
    # This variable will check when should the program multiply and when it shouldn't
    isMultiply = False
    # In order for the program to work the loop must be done backwards
    for i in range(len(number))[::-1]:
        if isMultiply == True:
            # If the code multiplies it will make sure it doesn't get double digit numbers
            if 2 * int(number[i]) >= 10:
                # If it does then the str function will turn the number into a string to simplify the procedure
                doubleDigit = str(2 * int(number[i]))
                # I used the fact that strings are just character arrays to simplify the code
                sumCard += int(doubleDigit[0]) + int(doubleDigit[1])
            else:
                # If there aren't any double digits then the program can add the numbers directly
                sumCard += 2 * int(number[i])
            # The program then turns the multiplication to False
            isMultiply = False
        else:
            # If it doesn't multiply then it can directly add the digit
            sumCard += int(number[i])
            # The program then turns the multiplication to True
            isMultiply = True
    # If the first digit of the sum isn't 0 then it isn't a credit card
    if (sumCard % 10 != 0):
        print("INVALID")
        return
    else:
        # Otherwise the code checks the type of credit card of the user
        if ((int(number[0]) == 3) and (int(number[1]) == 4 or int(number[1]) == 7) and len(number) == 15):
            print("AMEX")
        elif ((int(number[0]) == 5) and (int(number[1]) <= 5 and int(number[1]) > 0) and len(number) == 16):
            print("MASTERCARD")
        elif ((int(number[0]) == 4) and (len(number) == 16 or len(number) == 13)):
            print("VISA")
        else:
            print("INVALID")


main()
