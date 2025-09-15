import csv
import sys

from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

TEST_SIZE = 0.4


def main():
    # Check command-line arguments
    if len(sys.argv) != 2:
        sys.exit("Usage: python shopping.py data")

    # Load data from spreadsheet and split into train and test sets
    evidence, labels = load_data(sys.argv[1])
    X_train, X_test, y_train, y_test = train_test_split(
        evidence, labels, test_size=TEST_SIZE
    )

    # Train model and make predictions
    model = train_model(X_train, y_train)
    predictions = model.predict(X_test)
    sensitivity, specificity = evaluate(y_test, predictions)

    # Print results
    print(f"Correct: {(y_test == predictions).sum()}")
    print(f"Incorrect: {(y_test != predictions).sum()}")
    print(f"True Positive Rate: {100 * sensitivity:.2f}%")
    print(f"True Negative Rate: {100 * specificity:.2f}%")


def load_data(filename):
    """
    Load shopping data from a CSV file `filename` and convert into a list of
    evidence lists and a list of labels. Return a tuple (evidence, labels).

    evidence should be a list of lists, where each list contains the
    following values, in order:
        - Administrative, an integer
        - Administrative_Duration, a floating point number
        - Informational, an integer
        - Informational_Duration, a floating point number
        - ProductRelated, an integer
        - ProductRelated_Duration, a floating point number
        - BounceRates, a floating point number
        - ExitRates, a floating point number
        - PageValues, a floating point number
        - SpecialDay, a floating point number
        - Month, an index from 0 (January) to 11 (December)
        - OperatingSystems, an integer
        - Browser, an integer
        - Region, an integer
        - TrafficType, an integer
        - VisitorType, an integer 0 (not returning) or 1 (returning)
        - Weekend, an integer 0 (if false) or 1 (if true)

    labels should be the corresponding list of labels, where each label
    is 1 if Revenue is true, and 0 otherwise.
    """
    # The allEvidences and allLabels lists will hold all the data collected from the file
    allEvidences = []
    allLabels = []
    with open(filename, newline="") as csvfile:
        # While reading the file, the code simplifies the lecture of months with the months dictionary
        months = {
            "Jan": 0,
            "Feb": 1,
            "Mar": 2,
            "Apr": 3,
            "May": 4,
            "June": 5,
            "Jul": 6,
            "Aug": 7,
            "Sep": 8,
            "Oct": 9,
            "Nov": 10,
            "Dec": 11,
        }
        # The reader variable will evaluate each row of the file
        reader = csv.DictReader(csvfile)
        # For each row in reader, the evidence and labels will be obtained
        for row in reader:
            evidence = []
            # Searching by keys simplifies the information
            keys = list(row.keys())
            # These for will loop each key and obtain the value for the evidence
            for i in range(len(keys) - 1):
                # This if sequence, simplified the obtention of data
                if i < 6 and i % 2 == 0:
                    evidence.append(int(row[keys[i]]))
                # There was a pattern which allowed the code to be a bit simpler
                elif i < 10:
                    evidence.append(float(row[keys[i]]))
                elif i == 10:
                    monthName = row[keys[i]]
                    monthNumber = months[monthName]
                    evidence.append(int(monthNumber))
                elif i < 15:
                    evidence.append(int(row[keys[i]]))
                elif i == 15:
                    if row[keys[i]] == "Returning_Visitor":
                        evidence.append(int(1))
                    else:
                        evidence.append(int(0))
                else:
                    if row[keys[i]] == "FALSE":
                        evidence.append(int(0))
                    else:
                        evidence.append(int(1))
            # The False and true statements were, so they couldn't be transformed to integers directly
            if row[keys[17]] == "FALSE":
                label = int(0)
            else:
                label = int(1)
            # Once the entire evidence was obtained, the evidence and the label was appended to the lists
            allEvidences.append(evidence)
            allLabels.append(label)
    # Finally all data was put inside a tuple which was returned by the function
    data = (allEvidences, allLabels)
    return data
    # raise NotImplementedError


def train_model(evidence, labels):
    """
    Given a list of evidence lists and a list of labels, return a
    fitted k-nearest neighbor model (k=1) trained on the data.
    """
    # The Neighbor model is created by the classifier
    model = KNeighborsClassifier(n_neighbors=1)
    # With all the evidence and labels obtained, all data is fitted to the model
    model.fit(evidence, labels)
    # With the model ready it is returned
    return model
    # raise NotImplementedError


def evaluate(labels, predictions):
    """
    Given a list of actual labels and a list of predicted labels,
    return a tuple (sensitivity, specificity).

    Assume each label is either a 1 (positive) or 0 (negative).

    `sensitivity` should be a floating-point value from 0 to 1
    representing the "true positive rate": the proportion of
    actual positive labels that were accurately identified.

    `specificity` should be a floating-point value from 0 to 1
    representing the "true negative rate": the proportion of
    actual negative labels that were accurately identified.
    """
    # Sensitivity and Specifity are the main values returned
    sensitivity = 0
    specifity = 0
    # The counters are used to scale the Sensitivity and Specifity to a number between 0 and 1
    counterSensitivity = 0
    counterSpecifity = 0
    # For each value in labels
    for i in range(len(labels)):
        # If label is positive, then sensitiviy is modified
        if labels[i] == 1:
            counterSensitivity += 1
            if labels[i] == predictions[i]:
                sensitivity += 1
        # Otherwise specifity is evaluated
        elif labels[i] == 0:
            counterSpecifity += 1
            if labels[i] == predictions[i]:
                specifity += 1
    # With all data obtained the amounts are divided by the total values to become a range from 0 to 1
    sensitivity /= counterSensitivity
    specifity /= counterSpecifity
    # In the end the values are returned as a tuple
    results = (sensitivity, specifity)
    return results
    # raise NotImplementedError


if __name__ == "__main__":
    main()
