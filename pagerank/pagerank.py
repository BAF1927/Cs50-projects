import os
import random
import re
import sys

DAMPING = 0.85
SAMPLES = 10000


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python pagerank.py corpus")
    corpus = crawl(sys.argv[1])
    ranks = sample_pagerank(corpus, DAMPING, SAMPLES)
    print(f"PageRank Results from Sampling (n = {SAMPLES})")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")
    ranks = iterate_pagerank(corpus, DAMPING)
    print(f"PageRank Results from Iteration")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")


def crawl(directory):
    """
    Parse a directory of HTML pages and check for links to other pages.
    Return a dictionary where each key is a page, and values are
    a list of all other pages in the corpus that are linked to by the page.
    """
    pages = dict()

    # Extract all links from HTML files
    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue
        with open(os.path.join(directory, filename)) as f:
            contents = f.read()
            links = re.findall(r"<a\s+(?:[^>]*?)href=\"([^\"]*)\"", contents)
            pages[filename] = set(links) - {filename}

    # Only include links to other pages in the corpus
    for filename in pages:
        pages[filename] = set(
            link for link in pages[filename]
            if link in pages
        )

    return pages


def transition_model(corpus, page, damping_factor):
    """
    Return a probability distribution over which page to visit next,
    given a current page.

    With probability `damping_factor`, choose a link at random
    linked to by `page`. With probability `1 - damping_factor`, choose
    a link at random chosen from all pages in the corpus.
    """
    #First the code creates the dictonary that will be returned
    pageStats = dict()
    #Sum was a sample variable to make sure the result is 1
    #sum = 0
    #If the website has 0 links, then all the websites have the same chances to be selected next
    if(len(corpus[page]) == 0):
        for website in corpus:
            pageStats[website] = 1/len(corpus)
    else:
        #As the algorithm stated there were two conditions, the equation is divided in two variables
        condition1 = (1 - damping_factor)/len(corpus)
        condition2 = damping_factor/len(corpus[page])
        #All the websites will check if they are in a page
        for website in corpus:
            if website in corpus[page]:
                #If they are in the page both conditions apply to them
                pageStats[website] = condition2 + condition1
                #sum +=  condition2 + condition1
            else:
                 #If not only the first condition is applied
                 pageStats[website] = condition1
                 #sum += condition1
    #Finally the code returns the pageStats obtained
    return pageStats
    raise NotImplementedError


def sample_pagerank(corpus, damping_factor, n):
    """
    Return PageRank values for each page by sampling `n` pages
    according to transition model, starting with a page at random.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    #First the code creates the dictonary that will be returned
    pageRank = dict()
    #Counter helps establish the number of repetitions of samples
    counter = 1
    #keys is a list of all the keys of the dictionary. Basically a list of all the names of the websites.
    keys = list(corpus.keys())
    #randomPage selects a random key, however this value is returned as an array
    randomPage = random.choices(keys)
    #So to prevent errors, then it transforms itself to the first object in the random list.
    randomPage = str(randomPage[0])
    #For every page in keys, its start value in the ranking will be 0. Every page starts evenly.
    for i in keys:
        pageRank[i] = 0
    #This while obtains the data of all the samples
    while(counter <= n):
        #Each random website selected obtains one point.
        pageRank[randomPage] += 1
        #Then a transition model is made based on that website
        pageStats = transition_model(corpus, randomPage, damping_factor)
        #The weight is an array that will hold all the probabilities of selecting a page
        weight = []
        for i in keys:
            #Every value is stored in an array since weight can't be a dictionary.
            weight.append(pageStats[i])
        #Then the code selects a random page based on the wight
        randomPage = random.choices(keys, weight)
        randomPage = str(randomPage[0])
        #Finally the counter increments to go to the next sample or stop sampling
        counter += 1
    #Before returning the page rank all values must be divided by the amount of samples made
    for i in keys:
        pageRank[i] /= n
    #Once all the values are ready, the pageRank is returned.
    return pageRank
    raise NotImplementedError


def iterate_pagerank(corpus, damping_factor):
    """
    Return PageRank values for each page by iteratively updating
    PageRank values until convergence.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    #First the code creates the dictonary that will be returned
    pageRank = dict()
    #The repeat variable will make sure the loop doesn't end until every single rank doesn't change more than 0.001
    repeat = True
    #keys is a list of all the keys of the dictionary. Basically a list of all the names of the websites.
    keys = list(corpus.keys())
    #numLinks is the number of websites in total
    numLinks = len(keys)
    #Sum was a sample variable to make sure the result is 1
    #sum = 0
    #For every page in keys, its start value in the ranking will be 0. Every page starts evenly.
    for i in keys:
        pageRank[i] = 1/numLinks
    while (repeat == True):
        #The sum will reset since the repetitions vary
        sum = 0
        #repeat is set to false
        repeat = False
        #previousPageRank will hold a copy of the page ranks
        previousPageRank = pageRank.copy()
        #Here the condtitions are declared to be used later
        condition1 = 0
        condition2 = 0
        #for every page in keys the page rank will be calculated
        for page in keys:
            #Condtitions are reseted
            condition1 = 0
            condition2 = 0
            #For every page the sum of the second condition will be evaluated.
            for i in keys:
                if page in corpus[i]:
                    condition2 += previousPageRank[i] / len(corpus[i])
                elif len(corpus[i]) == 0:
                    condition2 += previousPageRank[i] / len(keys)
            #In the end the sum is multiplied by the damping_factor
            condition2 *= damping_factor
            condition1 = (1-damping_factor) / numLinks
            #Once both conditions are ready, the page probability is calculated
            pageRank[page] = condition1 + condition2
        #After the new pageRank is caluculated, all the page ranks will be compared by the previous one
        for i in pageRank:
            #sum += pageRank[i]
            #if the page rank difference is greater than 0.001, the loop will repeat
            if(max(previousPageRank[i] , pageRank[i]) - min(previousPageRank[i], pageRank[i]) > 0.001):
                repeat = True
    #In the end page rank is returned
    return pageRank
    #raise NotImplementedError


if __name__ == "__main__":
    main()
