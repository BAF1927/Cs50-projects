import csv
import itertools
import sys

PROBS = {
    # Unconditional probabilities for having gene
    "gene": {2: 0.01, 1: 0.03, 0: 0.96},
    "trait": {
        # Probability of trait given two copies of gene
        2: {True: 0.65, False: 0.35},
        # Probability of trait given one copy of gene
        1: {True: 0.56, False: 0.44},
        # Probability of trait given no gene
        0: {True: 0.01, False: 0.99},
    },
    # Mutation probability
    "mutation": 0.01,
}


def main():
    # Check for proper usage
    if len(sys.argv) != 2:
        sys.exit("Usage: python heredity.py data.csv")
    people = load_data(sys.argv[1])

    # Keep track of gene and trait probabilities for each person
    probabilities = {
        person: {"gene": {2: 0, 1: 0, 0: 0}, "trait": {True: 0, False: 0}}
        for person in people
    }

    # Loop over all sets of people who might have the trait
    names = set(people)
    for have_trait in powerset(names):
        # Check if current set of people violates known information
        fails_evidence = any(
            (
                people[person]["trait"] is not None
                and people[person]["trait"] != (person in have_trait)
            )
            for person in names
        )
        if fails_evidence:
            continue

        # Loop over all sets of people who might have the gene
        for one_gene in powerset(names):
            for two_genes in powerset(names - one_gene):
                # Update probabilities with new joint probability
                p = joint_probability(people, one_gene, two_genes, have_trait)
                update(probabilities, one_gene, two_genes, have_trait, p)

    # Ensure probabilities sum to 1
    normalize(probabilities)

    # Print results
    for person in people:
        print(f"{person}:")
        for field in probabilities[person]:
            print(f"  {field.capitalize()}:")
            for value in probabilities[person][field]:
                p = probabilities[person][field][value]
                print(f"    {value}: {p:.4f}")


def load_data(filename):
    """
    Load gene and trait data from a file into a dictionary.
    File assumed to be a CSV containing fields name, mother, father, trait.
    mother, father must both be blank, or both be valid names in the CSV.
    trait should be 0 or 1 if trait is known, blank otherwise.
    """
    data = dict()
    with open(filename) as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row["name"]
            data[name] = {
                "name": name,
                "mother": row["mother"] or None,
                "father": row["father"] or None,
                "trait": (
                    True
                    if row["trait"] == "1"
                    else False
                    if row["trait"] == "0"
                    else None
                ),
            }
    return data


def powerset(s):
    """
    Return a list of all possible subsets of set s.
    """
    s = list(s)
    return [
        set(s)
        for s in itertools.chain.from_iterable(
            itertools.combinations(s, r) for r in range(len(s) + 1)
        )
    ]


def joint_probability(people, one_gene, two_genes, have_trait):
    """
    Compute and return a joint probability.

    The probability returned should be the probability that
        * everyone in set `one_gene` has one copy of the gene, and
        * everyone in set `two_genes` has two copies of the gene, and
        * everyone not in `one_gene` or `two_gene` does not have the gene, and
        * everyone in set `have_trait` has the trait, and
        * everyone not in set` have_trait` does not have the trait.
    """
    # The allChances array holds all the individual probabilities of the conditions of the joint probability
    allChances = []
    # For every person the program will calculate their respective probabilities
    for person in people:
        # prob1 and prob2 are the traits and gene probabilities
        prob1 = 0
        prob2 = 0
        # probM and probF are the probabilities calculated based on the genes of the mother and father
        probM = 1
        probF = 1
        # geneNumber is the number of genes that the person has
        geneNumber = 0
        # The mother and father variables hold the name of each entity
        mother = people[person]["mother"]
        father = people[person]["father"]
        # Here the geneNumber is selected based on the list the person is located
        if person in one_gene:
            geneNumber = 1
        elif person in two_genes:
            geneNumber = 2
        else:
            geneNumber = 0
        # Based on the number of genes and if the person has parents is the result
        if people[person]["mother"] == None:
            # This is the general probability of heredity
            prob1 = PROBS["gene"][geneNumber]
        else:
            # For the sons and daughters, first the program gets the probabilities of getting it from the mother
            if mother in one_gene:
                probM = 0.5
            elif mother in two_genes:
                probM = 1 - PROBS["mutation"]
            else:
                probM = PROBS["mutation"]
            # Then the program obtains the probability of getting it from the father
            if father in one_gene:
                probF = 0.5
            elif father in two_genes:
                probF = 1 - PROBS["mutation"]
            else:
                probF = PROBS["mutation"]
            # Based on the person's genes is how the probabilities obtained will be used
            if geneNumber == 1:
                prob1 = (probM * (1 - probF)) + (probF * (1 - probM))
            elif geneNumber == 2:
                prob1 = probM * probF
            else:
                prob1 = (1 - probM) * (1 - probF)

        # Probability of Trait
        if person in have_trait:
            # The probability of having and not having the trait is independent from the gene
            prob2 = PROBS["trait"][geneNumber][True]
        else:
            prob2 = PROBS["trait"][geneNumber][False]
        # Finally the probability of trait and gene is multiplied since it is an and condition
        allChances.append(prob1 * prob2)
    # In the end all the probabilities are multiplied to obtain the joned probability
    probability = 1
    for x in allChances:
        probability *= x
    return probability


def update(probabilities, one_gene, two_genes, have_trait, p):
    """
    Add to `probabilities` a new joint probability `p`.
    Each person should have their "gene" and "trait" distributions updated.
    Which value for each distribution is updated depends on whether
    the person is in `have_gene` and `have_trait`, respectively.
    """
    # For each person in probabilities the genes and traits data will be modified
    for person in probabilities:
        # First the code obtains the geneNumber
        if person in one_gene:
            geneNumber = 1
        elif person in two_genes:
            geneNumber = 2
        else:
            geneNumber = 0
        # The geneNumber allows for a direct modification to the dictionary
        probabilities[person]["gene"][geneNumber] += p
        # Then the have trait probabilities are modified based on the p
        if person in have_trait:
            probabilities[person]["trait"][True] += p
        else:
            probabilities[person]["trait"][False] += p


def normalize(probabilities):
    """
    Update `probabilities` such that each probability distribution
    is normalized (i.e., sums to 1, with relative proportions the same).
    """
    # Normalizing the probabilities is just looping troghout the dictionary
    for person in probabilities:
        totalGene = 0
        totalTraits = 0
        # First the total sum has to be obtained
        for i in probabilities[person]["gene"]:
            totalGene += probabilities[person]["gene"][i]
        # Then each value is divided by the total amount since it is a value from 0 to 1
        for i in probabilities[person]["gene"]:
            probabilities[person]["gene"][i] /= totalGene
        # The same happens to the trait condition
        for i in probabilities[person]["trait"]:
            totalTraits += probabilities[person]["trait"][i]
        for i in probabilities[person]["trait"]:
            probabilities[person]["trait"][i] /= totalTraits


if __name__ == "__main__":
    main()
