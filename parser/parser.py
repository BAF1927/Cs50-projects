import nltk
#Imported word_tokenize
from nltk.tokenize import word_tokenize
import sys

TERMINALS = """
Adj -> "country" | "dreadful" | "enigmatical" | "little" | "moist" | "red"
Adv -> "down" | "here" | "never"
Conj -> "and" | "until"
Det -> "a" | "an" | "his" | "my" | "the"
N -> "armchair" | "companion" | "day" | "door" | "hand" | "he" | "himself"
N -> "holmes" | "home" | "i" | "mess" | "paint" | "palm" | "pipe" | "she"
N -> "smile" | "thursday" | "walk" | "we" | "word"
P -> "at" | "before" | "in" | "of" | "on" | "to"
V -> "arrived" | "came" | "chuckled" | "had" | "lit" | "said" | "sat"
V -> "smiled" | "tell" | "were"
"""
#AP is Adjective Phrase
#After an extensive research in the Cambridge dictionary website, this are all the rules I found
NONTERMINALS = """
S -> NP VP| NP VP NP|S Conj S | S Conj VP NP
NP -> N | Det N | Det AP N | NP Conj NP | AP N | NP Adv | Det N Adv |NP P NP | NP det NP
VP -> V | V P | V NP | V Adv | Adv V |Adv V NP |Adv V NP P NP
AP -> Adj Adj | AP Adj | Adj
"""

grammar = nltk.CFG.fromstring(NONTERMINALS + TERMINALS)
parser = nltk.ChartParser(grammar)


def main():

    # If filename specified, read sentence from file
    if len(sys.argv) == 2:
        with open(sys.argv[1]) as f:
            s = f.read()

    # Otherwise, get sentence as input
    else:
        s = input("Sentence: ")

    # Convert input into list of words
    s = preprocess(s)

    # Attempt to parse sentence
    try:
        trees = list(parser.parse(s))
    except ValueError as e:
        print(e)
        return
    if not trees:
        print("Could not parse sentence.")
        return

    # Print each tree with noun phrase chunks
    for tree in trees:
        tree.pretty_print()

        print("Noun Phrase Chunks")
        for np in np_chunk(tree):
            print(" ".join(np.flatten()))


def preprocess(sentence):
    """
    Convert `sentence` to a list of its words.
    Pre-process sentence by converting all characters to lowercase
    and removing any word that does not contain at least one alphabetic
    character.
    """
    #First the sentence is set to lower case
    sentence = sentence.lower()
    #Then the sentence is turned into a list of words
    wordList = word_tokenize(sentence)
    #The eliminateWords list is to containe all the extra characters included in the list
    eliminateWords = []
    #Every word in the list is going to be evaluated
    for word in wordList:
        validWord = False
        #If none of the characters in the word is a letter, then that word is invalid
        for letter in word:
            if letter.isalpha():
                validWord = True
        #Since values can't be eliminated while iterating, they are stored in the eliminateWords list
        if(validWord == False):
            eliminateWords.append(word)
    #For every sequence of characters found, they will be eliminated from the list
    for word in eliminateWords:
        #This sequences are commas, points, and numbers
        wordList.remove(word)
    return wordList
    raise NotImplementedError


def np_chunk(tree):
    """
    Return a list of all noun phrase chunks in the sentence tree.
    A noun phrase chunk is defined as any subtree of the sentence
    whose label is "NP" that does not itself contain any other
    noun phrases as subtrees.
    """
    #Chunks is a list of all noun phrases
    chunks = []
    #Every branch in the subtree is evaluated
    for subtree in tree.subtrees():
        #If the subtree has an NP label, then its branches will be evaluated
        if(subtree.label() == "NP"):
            finalNounPhrase = True
            #If any of the branches, without including itself, is NP then it isn't the root Noun phrase
            for subtree2 in subtree.subtrees():
                if(subtree2.label() == "NP" and subtree != subtree2):
                    finalNounPhrase = False
            #If a noun phrase passes all the evaluations then it is appended to the list
            if(finalNounPhrase == True):
                chunks.append(subtree)
    #In the end the list is returned
    return chunks
    raise NotImplementedError


if __name__ == "__main__":
    main()
