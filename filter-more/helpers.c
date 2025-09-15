#include "helpers.h"
#include <math.h>
// Convert image to grayscale
void grayscale(int height, int width, RGBTRIPLE image[height][width])
{
    //The average variable will contain the average color of the pixel.
    float average = 0.00;
    //This for will loop towards all the rows of the image.
    for (int j = 0; j < height; j++)
    {
        //This for will loop towards all the columns of the image.
        for (int i = 0; i < width; i++)
        {
            //The code will modify the amount of red, blue and green if they aren't the same
            if (image[j][i].rgbtBlue != image[j][i].rgbtGreen || image[j][i].rgbtBlue != image[j][i].rgbtRed)
            {
                //Here the code calculates the average of the amount of red, blue and green.
                average = round((image[j][i].rgbtBlue + image[j][i].rgbtGreen + image[j][i].rgbtRed) / 3.0);
                if (average > 255)
                {
                    average = 255;
                }
                //Once the code is done calculating the average it applies it in the pixel analayzed.
                image[j][i].rgbtBlue = average;
                image[j][i].rgbtGreen = average;
                image[j][i].rgbtRed = average;
            }
        }
    }
    return;
}

// Reflect image horizontally
void reflect(int height, int width, RGBTRIPLE image[height][width])
{
    //In order to reflect I utilized an array containing the inverted pixels of the row.
    RGBTRIPLE clone[width];
    //The values of the image will change per row
    for (int j = 0; j < height; j++)
    {
        //This for will store the values backwards of the row
        for (int i = 0; i < width; i++)
        {

            clone[i] = image[j][(width - 1) - i];
        }
        //Once the code has all the pixels backwards it will send it to the original image.
        for (int i = 0; i < width; i++)
        {
            image[j][i] = clone[i];
        }
    }
    return;
}

// Blur image
void blur(int height, int width, RGBTRIPLE image[height][width])
{
    //This time I used a complete clone of the original image to swap the values
    RGBTRIPLE clone[height][width];
    //This time I needed the average value per color to make the chage
    float averageBlue = 0.00;
    float averageRed = 0.00;
    float averageGreen = 0.00;
    //Counter helps to check the zone of pixels to divide properly each pixel
    double counter = 0.00;
    for (int j = 0; j < height; j++)
    {
        for (int i = 0; i < width; i++)
        {
            //First I made sure that the values are reseted per each pixel
            averageBlue = 0.00;
            averageRed = 0.00;
            averageGreen = 0.00;
            counter = 0.00;
            //Basically each if of the code checks if the pixels adjacent to it exists and adds it to the average
            if (i > 0)
            {
                averageBlue += image[j][i - 1].rgbtBlue;
                averageRed += image[j][i - 1].rgbtRed;
                averageGreen += image[j][i - 1].rgbtGreen;
                counter += 1.00;
            }
            if (j > 0 && i > 0)
            {
                averageBlue += image[j - 1][i - 1].rgbtBlue;
                averageRed += image[j - 1][i - 1].rgbtRed;
                averageGreen += image[j - 1][i - 1].rgbtGreen;
                counter += 1.00;
            }
            if (j + 1 < height && i > 0)
            {
                averageBlue += image[j + 1][i - 1].rgbtBlue;
                averageRed += image[j + 1][i - 1].rgbtRed;
                averageGreen += image[j + 1][i - 1].rgbtGreen;
                counter += 1.00;
            }
            if (i + 1 < width)
            {
                averageBlue += image[j][i + 1].rgbtBlue;
                averageRed += image[j][i + 1].rgbtRed;
                averageGreen += image[j][i + 1].rgbtGreen;
                counter += 1.00;
            }
            if (j > 0 && i + 1 < width)
            {
                averageBlue += image[j - 1][i + 1].rgbtBlue;
                averageRed += image[j - 1][i + 1].rgbtRed;
                averageGreen += image[j - 1][i + 1].rgbtGreen;
                counter += 1.00;
            }
            if (j + 1 < height && i + 1 < width)
            {
                averageBlue += image[j + 1][i + 1].rgbtBlue;
                averageRed += imyage[j + 1][i + 1].rgbtRed;
                averageGreen += image[j + 1][i + 1].rgbtGreen;
                counter += 1.00;
            }
            if (j + 1 < height)
            {
                averageBlue += image[j + 1][i].rgbtBlue;
                averageRed += image[j + 1][i].rgbtRed;
                averageGreen += image[j + 1][i].rgbtGreen;
                counter += 1.00;
            }
            if (j > 0)
            {
                averageBlue += image[j - 1][i].rgbtBlue;
                averageRed += image[j - 1][i].rgbtRed;
                averageGreen += image[j - 1][i].rgbtGreen;
                counter += 1.00;
            }
            averageBlue += image[j][i].rgbtBlue;
            averageRed += image[j][i].rgbtRed;
            averageGreen += image[j][i].rgbtGreen;
            counter += 1.00;
            //Once the code sums all the pixels, the code calculates the average
            averageBlue = round(averageBlue / counter);
            averageRed = round(averageRed / counter);
            averageGreen = round(averageGreen / counter);
            //The code makes sure there aren't values greater than 255
            if (averageBlue > 255)
            {
                averageBlue = 255;
            }
            if (averageRed > 255)
            {
                averageRed = 255;
            }
            if (averageGreen > 255)
            {
                averageGreen = 255;
            }
            //The code stores the results in a clone that will later pass its values to the original image.
            clone[j][i].rgbtBlue = averageBlue;
            clone[j][i].rgbtGreen = averageGreen;
            clone[j][i].rgbtRed = averageRed;
        }

    }
    //This fors will pass the clone values to the original image
    for (int j = 0; j < height; j++)
    {
        for (int i = 0; i < width; i++)
        {
            image[j][i] = clone[j][i];
        }
    }
    return;
}

// Detect edges
void edges(int height, int width, RGBTRIPLE image[height][width])
{
    //This time the code needs the results stored in a clone
    RGBTRIPLE clone[height][width];
    //This variables store temporarly the new tones of the pixel
    float resultBlue = 0.00;
    float resultRed = 0.00;
    float resultGreen = 0.00;
    //The g arrays will store the number of each color per pixel. 0 is blue, 1 is red, 2 is green
    float gX[3];
    float gY[3];
    for (int j = 0; j < height; j++)
    {
        for (int i = 0; i < width; i++)
        {
            //The code sets the g arrays to 0
            for (int k = 0; k < 3; k++)
            {
                gX[k] = 0;
                gY[k] = 0;
            }
            //Then the code checks if each pixel adjacent exists and stores the g values in it.
            if (i > 0)
            {
                gX[0] += (-2 * image[j][i - 1].rgbtBlue);
                gX[1] += (-2 * image[j][i - 1].rgbtRed);
                gX[2] += (-2 * image[j][i - 1].rgbtGreen);
            }
            if (j > 0 && i > 0)
            {
                gX[0] += (-1 * image[j - 1][i - 1].rgbtBlue);
                gX[1] += (-1 * image[j - 1][i - 1].rgbtRed);
                gX[2] += (-1 * image[j - 1][i - 1].rgbtGreen);
                gY[0] += (-1 * image[j - 1][i - 1].rgbtBlue);
                gY[1] += (-1 * image[j - 1][i - 1].rgbtRed);
                gY[2] += (-1 * image[j - 1][i - 1].rgbtGreen);
            }
            if (j + 1 < height && i > 0)
            {
                gX[0] += (-1 * image[j + 1][i - 1].rgbtBlue);
                gX[1] += (-1 * image[j + 1][i - 1].rgbtRed);
                gX[2] += (-1 * image[j + 1][i - 1].rgbtGreen);
                gY[0] += (1 * image[j + 1][i - 1].rgbtBlue);
                gY[1] += (1 * image[j + 1][i - 1].rgbtRed);
                gY[2] += (1 * image[j + 1][i - 1].rgbtGreen);
            }
            if (i + 1 < width)
            {
                gX[0] += (2 * image[j][i + 1].rgbtBlue);
                gX[1] += (2 * image[j][i + 1].rgbtRed);
                gX[2] += (2 * image[j][i + 1].rgbtGreen);
            }
            if (j > 0 && i + 1 < width)
            {
                gX[0] += (1 * image[j - 1][i + 1].rgbtBlue);
                gX[1] += (1 * image[j - 1][i + 1].rgbtRed);
                gX[2] += (1 * image[j - 1][i + 1].rgbtGreen);
                gY[0] += (-1 * image[j - 1][i + 1].rgbtBlue);
                gY[1] += (-1 * image[j - 1][i + 1].rgbtRed);
                gY[2] += (-1 * image[j - 1][i + 1].rgbtGreen);
            }
            if (j + 1 < height && i + 1 < width)
            {
                gX[0] += (1 * image[j + 1][i + 1].rgbtBlue);
                gX[1] += (1 * image[j + 1][i + 1].rgbtRed);
                gX[2] += (1 * image[j + 1][i + 1].rgbtGreen);
                gY[0] += (1 * image[j + 1][i + 1].rgbtBlue);
                gY[1] += (1 * image[j + 1][i + 1].rgbtRed);
                gY[2] += (1 * image[j + 1][i + 1].rgbtGreen);
            }
            if (j + 1 < height)
            {
                gY[0] += (2 * image[j + 1][i].rgbtBlue);
                gY[1] += (2 * image[j + 1][i].rgbtRed);
                gY[2] += (2 * image[j + 1][i].rgbtGreen);
            }
            if (j > 0)
            {
                gY[0] += (-2 * image[j - 1][i].rgbtBlue);
                gY[1] += (-2 * image[j - 1][i].rgbtRed);
                gY[2] += (-2 * image[j - 1][i].rgbtGreen);
            }
            //The results store the square root of the sum of the g squared
            resultBlue = round(sqrt(pow(gX[0], 2) + pow(gY[0], 2)));
            resultRed = round(sqrt(pow(gX[1], 2) + pow(gY[1], 2)));
            resultGreen = round(sqrt(pow(gX[2], 2) + pow(gY[2], 2)));
            //The code makes sure there aren't any values greater than 255
            if (resultBlue > 255)
            {
                resultBlue = 255;
            }
            if (resultRed > 255)
            {
                resultRed = 255;
            }
            if (resultGreen > 255)
            {
                resultGreen = 255;
            }
            //The code stores the values in the cloned image
            clone[j][i].rgbtBlue = resultBlue;
            clone[j][i].rgbtGreen = resultGreen;
            clone[j][i].rgbtRed = resultRed;
        }

    }
    //Once everything is analysed the code passes the values to the original image
    for (int j = 0; j < height; j++)
    {
        for (int i = 0; i < width; i++)
        {
            image[j][i] = clone[j][i];
        }
    }

    return;
}
