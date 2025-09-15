# TODO
from cs50 import get_string
# First the program asks the user for the text
text = get_string("Text: ")
# To simplify the procedure the code sets the letters to lower case
lowerText = text.lower()
# Each counter variable counts the appearances in the text
counterLetters = 0
counterWords = 1
counterSentences = 0
# This for loop checks the letters, words and sentences of the text
for i in range(len(text)):
    # The ord function returns the ASCII value of the string
    if ord(lowerText[i]) >= 97 and ord(lowerText[i]) <= 122:
        counterLetters += 1
    if text[i] == " ":
        counterWords += 1
    if text[i] == "?" or text[i] == "." or text[i] == "!":
        counterSentences += 1
# Then with the values obtained the code will find the grade level of the text
L = (counterLetters / counterWords) * 100
S = (counterSentences / counterWords) * 100
grade = round((0.0588 * L - 0.296 * S - 15.8))
# Finally the program will print the results
if grade < 1:
    print("Before Grade 1")
elif grade > 16:
    print("Grade 16+")
else:
    print("Grade " + str(grade))
