#include <cs50.h>
#include <stdio.h>

int main(void)
{
    int height = 0;
    int length = 0;
    do
    {
        height = get_int("Height: ");
    }
    while (height < 1 || height > 8);

    length = height - 1;

    for (int i = 0; i < height; i++)
    {
        for (int j = 1; j <= height; j++)
        {
            if (j > length)
            {
                printf("#");
            }
            else
            {
                printf(" ");
            }
        }
        printf("  ");
        for (int j = 0; j <= height; j++)
        {
            if (j <= i)
            {
                printf("#");
            }
        }
        printf("\n");
        length--;
    }
}