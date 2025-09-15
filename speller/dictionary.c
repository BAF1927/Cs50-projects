// Implements a dictionary's functionality
#include <cs50.h>
#include <strings.h>
#include <string.h>
#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include "dictionary.h"

// Represents a node in a hash table
typedef struct node
{
    //The word that will be stored
    char word[LENGTH + 1];
    //The next node
    struct node *next;
}
node;

// TODO: Choose number of buckets in hash table
const unsigned int N = 26;
//This variable will store the total amount of words in the dictionary
int wordCounter = 0;
// Hash table
node *table[N];

//This function will check if the word exists in the dictionary
bool traverseLinkedList(node *n, const char *word, bool checker)
{
    // TODO: Handle base case
    //This if makes sure that if at any value the checker is false then it will return false
    if (n == NULL && checker == false)
    {
        return checker;
    }
    //Here the checker variable sees if at any point it the checker has been true
    checker = traverseLinkedList(n->next, word, false);
    //If checker has been true at some point or the word is the same it will return true
    if (strcasecmp(word, n->word) == 0 || checker == true)
    {
        checker = true;
    }
    else
    {
        checker = false;
    }
    return checker;
}
// Returns true if word is in dictionary, else false
bool check(const char *word)
{
    // TODO
    bool doubleCheck = traverseLinkedList(table[hash(word)], word, false);
    return doubleCheck;
}

// Hashes word to a number
unsigned int hash(const char *word)
{
    // TODO: Improve this hash function
    return toupper(word[0]) - 'A';
}

// Loads dictionary into memory, returning true if successful, else false
bool load(const char *dictionary)
{
    // TODO
    //Here the dictionary file is opened
    FILE *file = fopen(dictionary, "r");
    //If it is Null then there was an error
    if (file == NULL)
    {
        return false;
    }
    //The characters variable will basicaly store the words in the dictionary
    char characters[LENGTH + 1];
    //fscanf is a function that reads strings from files if there aren't any words left, it returns EOF
    while (fscanf(file, "%s", characters) !=  EOF)
    {
        //Here a new node is created and the code opens space for it
        node *n = malloc(sizeof(node));
        //strcpy() copies a string from a source into a destination
        strcpy(n->word, characters);
        //n->next can't be assigned until there is evidence that some words in the linked list exist
        n->next = NULL;
        if (table[hash(n->word)] == NULL)
        {
            //If the linke list of a letter hasn't started, then its first word is inserted
            table[hash(n->word)] = n;
        }
        else
        {
            //Otherwise the new node becomes the first value and points to the priginal first value
            n->next = table[hash(n->word)];
            table[hash(n->word)] = n;
        }
        //Here the code increases the amount of words
        wordCounter++;
    }
    //The file must be closed to prevent memory errors
    fclose(file);
    return true;
}

// Returns number of words in dictionary if loaded, else 0 if not yet loaded
unsigned int size(void)
{
    // TODO
    //Saved some time by updating the wordcounter while making the dictionary
    return wordCounter;
}
void freeNodes(node *n)
{
    //When it reaches Null then the code can start freeing the space in memory
    if (n == NULL)
    {
        return;
    }
    //Here the memory of the next value is freed
    freeNodes(n->next);
    //Finally the orignial word is freed
    free(n);
}
// Unloads dictionary from memory, returning true if successful, else false
bool unload(void)
{
    // TODO
    //The nodes of the table is freed one bucket at a time
    for (int i = 0; i <= 26; i++)
    {
        freeNodes(table[i]);
    }
    return true;
}


