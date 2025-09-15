#include <cs50.h>
#include <stdio.h>

void checkNumber(long Number);
long divider = 10;
int counter = 1;
int digit = 0;
long result = 0;
int currentDigit = 0;
int firstDigit = 0;
int secondDigit = 0;
int bonusDigit = 0;
int main(void)
{
    long number = get_long("Number: ");
    checkNumber(number);

}

void checkNumber(long Number)
{
    while (Number > 0)
    {
        //First I get the digit
        currentDigit = Number % 10;
        //Then I get rid of the digit to get the next digit
        Number = Number / 10;|
        //I make sure that I get the first two digits to make sure it is the right credit card
        secondDigit = firstDigit;
        firstDigit = currentDigit;
        if (counter % 2 > 0)
        {
            //If it is an odd space I can add inmediatley
            result += currentDigit;
        }
        else
        {
            //If it is an even space I need to check if the multplication of 2 has 2 digits
            currentDigit = currentDigit * 2;
            if (currentDigit >= 10)
            {
                bonusDigit = currentDigit % 10;
                currentDigit = currentDigit / 10;
            }
            result += bonusDigit + currentDigit;
        }
        //Finally I reset the bonusDigit variable and I increase the counter
        bonusDigit = 0;
        counter++;
    }
    //The counter was one space bigger but I needed it to check the space so I decreased it by one
    counter--;
    //Finally I need to check if the final digit of all the additions give 0
    result = result % 10;
    //Based on the data that I got and the requirements of the assigment I check out what type of credit card it is
    if ((firstDigit == 3 && (secondDigit == 4 || secondDigit == 7)) && counter == 15 && result == 0)
    {
        printf("AMEX\n");
    }
    else if ((firstDigit == 5 && (secondDigit >= 1 && secondDigit <= 5)) && counter == 16 && result == 0)
    {
        printf("MASTERCARD\n");
    }
    else if (firstDigit == 4 && (counter == 16 || counter == 13) && result == 0)
    {
        printf("VISA\n");
    }
    else
    {
        printf("INVALID\n");
    }
}