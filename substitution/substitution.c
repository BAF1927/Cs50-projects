#include <ctype.h>
#include <cs50.h>
#include <stdio.h>
#include <string.h>

int checkCommandLineArguments(int c, string v);
string changeText(string originalText, string key);
string alphabet = "abcdefghijklmnopqrstuvwxyz";

int main(int argc, string argv[])
    {
    //First I checked if there is only one commandLineArgument
    int check = checkCommandLineArguments(argc, argv[1]);
    if (check == 1)
    {
        return 1;
    }
    //Then I checked the length of the key
    int length = strlen(argv[1]);
    if (length != 26)
    {
        printf("Key must contain 26 characters.\n");
        return 1;
    }
    //Current letter is a variable that allowed me to compare characters with their respective numbers
    int currentLetter = 0;
    //This for makes sure there are only letters in the key
    for (int i = 0; i < 26; i++)
    {
        currentLetter = tolower(argv[1][i]);
        if (currentLetter < 97 || currentLetter > 122)
        {
            printf("Key must only contain alphabetic characters.\n");
            return 1;
        }
    }

    check = 0;
    currentLetter = 0;
    //This for checks if there are no repeated values
    for (int i = 0; i < 26; i++)
    {
        currentLetter = tolower(argv[1][i]);
        for (int j = 0; j < 26; j++)
        {
            if (j != i)
            {
                if (currentLetter == tolower(argv[1][j]))
                {
                    check = 1;
                }
            }
        }
    }
    //If there are any repeated values, we send the message and cancel the code.
    if (check == 1)
    {
        printf("Key must not contain repeated characters.\n");
        return 1;
    }
    //Finally we send the message.
    string plainText = get_string("plain text: ");
    string cipherText = changeText(plainText, argv[1]);
    printf("ciphertext: %s\n", cipherText);

}

int checkCommandLineArguments(int c, string v)
{
    if (c > 2 || v == (void *)0)
    {
        printf("Usage: ./substitution key\n");
        return 1;
    }
    else
    {
        return 0;
    }
}

string changeText(string originalText, string key)
{
    int ogTextLength = strlen(originalText);
    string newText = originalText;
    int currentNumber = 0;
    for (int i = 0; i < ogTextLength; i++)
    {
        if (tolower(newText[i]) >= 97 && tolower(newText[i]) <= 122)
        {
            if (islower(newText[i]))
            {
                currentNumber = newText[i];
                for (int j = 0; j < 26; j++)
                {
                    if (currentNumber == tolower(alphabet[j]))
                    {
                        newText[i] = tolower(key[j]);
                    }
                }
            }
            else if (isupper(newText[i]))
            {
                currentNumber = newText[i];
                for (int j = 0; j < 26; j++)
                {
                    if (currentNumber == toupper(alphabet[j]))
                    {
                        newText[i] = toupper(key[j]);
                    }
                }
            }
        }
    }
    return newText;
}
//./substitution qwertyuiopasdfghjklzxcvbnm
//abcdefghijklmnopqrstuvwxyz
