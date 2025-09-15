import csv
import sys


def main():
    # TODO: Check for command-line usage
    # Ensure correct usage
    if len(sys.argv) != 3:
        sys.exit("Usage: python dna.py databases/FILENAME.csv sequences/FILENAME.txt")
    # TODO: Read database file into a variable
    suspects = []
    # First the code gathers all the information from the csv file
    with open(sys.argv[1]) as myFile:
        readerObject = csv.DictReader(myFile)
        for row in readerObject:
            suspects.append(row)
    # This is a sample suspect. It is used for gathering the geneticData
    suspect = suspects[1]
    # TODO: Read DNA sequence file into a variable
    # The text variable will hold the entire DNA sequence
    text = ""
    with open(sys.argv[2]) as myFile:
        # The readlines() method returns each line of a txt file as an array
        text = myFile.readlines()
    # TODO: Find longest match of each STR in DNA sequence
    geneticData = []
    # Here the code stores the longest match of each STR in DNA sequence
    for i in suspect:
        if i != "name":
            geneticData.append(longest_match(text[0], i))
    # The counter and foundSuspect variable will help the code find the suspect
    counter = 0
    foundSuspect = "Yes"
    # TODO: Check database for matching profiles
    # The code checks each suspect data by row
    for row in suspects:
        # In each row the information is reseted
        counter = 0
        foundSuspect = "Yes"
        # The information is analyzed column by column
        for i in row:
            if i != "name":
                # Here the data is being compared if something is false then everything is false
                if geneticData[counter] != int(row[i]):
                    foundSuspect = "No"
                counter += 1
        # If the suspect is found then the program will print the name and close itself
        if foundSuspect == "Yes":
            print(row["name"])
            return
    print("No match")


def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""

    # Initialize variables
    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    # Check each character in sequence for most consecutive runs of subsequence
    for i in range(sequence_length):

        # Initialize count of consecutive runs
        count = 0

        # Check for a subsequence match in a "substring" (a subset of characters) within sequence
        # If a match, move substring to next potential match in sequence
        # Continue moving substring and checking for matches until out of consecutive matches
        while True:

            # Adjust substring start and end
            start = i + count * subsequence_length
            end = start + subsequence_length

            # If there is a match in the substring
            if sequence[start:end] == subsequence:
                count += 1

            # If there is no match in the substring
            else:
                break

        # Update most consecutive matches found
        longest_run = max(longest_run, count)

    # After checking for runs at each character in seqeuence, return longest run found
    return longest_run


main()
