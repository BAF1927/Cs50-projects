//First the code imports all the libraries it will need
#include <stdio.h>
#include <stdlib.h>
#include <getopt.h>
#include <stdint.h>
#include <stdio.h>
//Here the code creates the Byte datatype
typedef uint8_t BYTE;
//The main function is what will be executed in the code
int main(int argc, char *argv[])
{
    //argc checks the number of parameters from the user. there should be 2 because ./recover counts as 1
    if (argc != 2)
    {
        //Here the code will stop an tell the user how to use it
        printf("Usage: ./recover IMAGE");
        return 1;
    }
    //The *file pointer will point the file that is going to be read
    FILE *file = fopen(argv[1], "r");
    //If there is no file then the code will stop and say that it can't be opened
    if (file == NULL)
    {
        printf("Could not open %s.\n", argv[1]);
        return 2;
    }
    //Buffer is an array of 512 bytes because it will read 512 bytes at the same time
    BYTE buffer[512];
    //Counter is the number of jpegs found. It will be used for naming the file.
    int counter = 0;
    //The file name has 7 characters but the array needs more for the null values
    char fileName[8];
    //The output variable will represent the output files, it will be null currently
    FILE *output = NULL;
    //This while is what lets the code to read all the bytes, 512 at a time the original file
    while (fread(&buffer, sizeof(BYTE) * 512, 1, file) == 1)
    {
        /*Here it checks the first three bytes of the entire read, and if the hexadecimal values are the same
        of a jpeg, then it will create a new file and close the previous one, if there is any*/
        if (buffer[0] == 0xff && buffer[1] == 0xd8 && buffer[2] == 0xff && (buffer[3] & 0xf0) == 0xe0)
        {
            //If there is an opened file here it will be closed
            if (output != NULL)
            {
                fclose(output);
            }
            //This functions formats a string into a variable
            sprintf(fileName, "%03i.jpg", counter);
            //Since jpeg 0 exists, the counter will increment after the file has been written;
            counter++;
            //Here the next file begins to be written
            output = fopen(fileName, "w");
        }
        //If a file is already opened, then it will be written the next bytes
        if (output != NULL)
        {
            fwrite(&buffer, sizeof(BYTE) * 512, 1, output);
        }
    }
    //If any file is still opene then it will be closed
    if (output != NULL)
    {
        fclose(output);
    }
    fclose(file);
    return 0;
}