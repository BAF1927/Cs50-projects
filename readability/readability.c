#include <ctype.h>
#include <cs50.h>
#include <stdio.h>
#include <string.h>
#include <math.h>

float count_letters(string s);
int count_words(string s);
float count_sentences(string s);

int main(void)
{
    //First I made the variables to store the information
    string text = get_string("Text: ");
    float letters = count_letters(text);
    int words = count_words(text);
    float sentences = count_sentences(text);

    //Then used the index formula to find the grade
    int grade = round(0.0588 * ((letters / words) * 100) - 0.296  * ((sentences / words) * 100) - 15.8);

    //Finally checked the conditions and printed the text
    if (grade < 1)
    {
        printf("Before Grade 1\n");
    }
    else if (grade > 16)
    {
        printf("Grade 16+\n");
    }
    else
    {
        printf("Grade %i\n", grade);
    }

    /*printf("%f letters \n", letters);
    printf("%i words \n", words);
    printf("%f sentences \n", sentences);
    */
}

//Function for counting letters
float count_letters(string s)
{
    float numCharacters = 0.0;
    int length = strlen(s);
    for (int i = 0; i < length; i++)
    {
        if (tolower(s[i]) >= 97 && tolower(s[i]) <= 122)
        {
            numCharacters++;
        }
    }
    return numCharacters;
}

//Function for counting words
int count_words(string s)
{
    int numSpaces = 1;
    int length = strlen(s);
    for (int i = 0; i < length; i++)
    {
        if (s[i] == 32)
        {
            numSpaces++;
        }
    }
    return numSpaces;
}

//Function for counting sentences
float count_sentences(string s)
{
    float numSentences = 0.0;
    int length = strlen(s);
    for (int i = 0; i < length; i++)
    {
        if (s[i] == 46 || s[i] == 33 || s[i] == 63)
        {
            numSentences++;
        }
    }
    return numSentences;
}