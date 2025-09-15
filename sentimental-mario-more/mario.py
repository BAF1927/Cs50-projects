# TODO
# First the code imports the get_int() function from the cs50 library
from cs50 import get_int
height = 0
# Then the program asks the user the height of the pyramide until it acomplishes the requirements
while height <= 0 or height > 8:
    height = get_int("Height: ")
# In this for loop a pyramid with the height of the user is inserted
for i in range(height):
    # The first pyramid will have spaces so the code uses a for loop to add a # or a space
    for j in range(height + 1):
        if j + 1 > height - i:
            print("#", end="")
        else:
            if j != 0:
                print(" ", end="")
    # Before inserting the other side there must be 2 spaces in between
    print("  ", end="")
    # Finally the program prints the finall #. i can't be 0
    for j in range(i + 1):
        print("#", end="")
    # A skip line is inserted to print the next row
    print("\n", end="")

