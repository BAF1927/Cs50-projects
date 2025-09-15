#include <cs50.h>
#include <stdio.h>
#include <string.h>

// Max number of candidates
#define MAX 9

// preferences[i][j] is number of voters who prefer i over j
int preferences[MAX][MAX];

// locked[i][j] means i is locked in over j
bool locked[MAX][MAX];

// Each pair has a winner, loser
typedef struct
{
    int winner;
    int loser;
}
pair;

// Array of candidates
string candidates[MAX];
pair pairs[MAX * (MAX - 1) / 2];

int pair_count;
int candidate_count;

// Function prototypes
bool vote(int rank, string name, int ranks[]);
void record_preferences(int ranks[]);
void add_pairs(void);
void sort_pairs(void);
void lock_pairs(void);
void print_winner(void);

int main(int argc, string argv[])
{
    // Check for invalid usage
    if (argc < 2)
    {
        printf("Usage: tideman [candidate ...]\n");
        return 1;
    }

    // Populate array of candidates
    candidate_count = argc - 1;
    if (candidate_count > MAX)
    {
        printf("Maximum number of candidates is %i\n", MAX);
        return 2;
    }
    for (int i = 0; i < candidate_count; i++)
    {
        candidates[i] = argv[i + 1];
    }

    // Clear graph of locked in pairs
    for (int i = 0; i < candidate_count; i++)
    {
        for (int j = 0; j < candidate_count; j++)
        {
            locked[i][j] = false;
        }
    }

    pair_count = 0;
    int voter_count = get_int("Number of voters: ");

    // Query for votes
    for (int i = 0; i < voter_count; i++)
    {
        // ranks[i] is voter's ith preference
        int ranks[candidate_count];

        // Query for each rank
        for (int j = 0; j < candidate_count; j++)
        {
            string name = get_string("Rank %i: ", j + 1);

            if (!vote(j, name, ranks))
            {
                printf("Invalid vote.\n");
                return 3;
            }
        }

        record_preferences(ranks);

        printf("\n");
    }

    add_pairs();
    sort_pairs();
    lock_pairs();
    print_winner();
    return 0;
}

// Update ranks given a new vote
bool vote(int rank, string name, int ranks[])
{
    // TODO
    //First I will get the votes based on their ranking selection
    for (int i = 0; i < candidate_count; i++)
    {
        //If the name of the candidate chosen exists then it will add a vote
        if (strcmp(name, candidates[i]) == 0)
        {
            ranks[rank] = i;
            return true;
        }
    }
    return false;
}

// Update preferences given one voter's ranks
void record_preferences(int ranks[])
{
    // TODO
    //Then I am going check which are the most prefered candidates
    //j represents the more prefered candidate
    for (int j = 0; j < candidate_count; j++)
    {
        //i represents the less prefered candidates
        for (int i = j + 1; i < candidate_count; i++)
        {
            //Here I add the scores of preferences
            preferences[ranks[j]][ranks[i]]++;
        }
    }
    return;
}

// Record pairs of candidates where one is preferred over the other
void add_pairs(void)
{
    // TODO
    //Now I am going to make the pairs of who is prefered more than the other
    //j represents the current candidate being evaluated while i is the following candidates
    for (int j = 0; j < candidate_count; j++)
    {
        for (int i = j + 1; i < candidate_count; i++)
        {
            /*If candidate j is voted as better of Candidate i, then the pair count will increase and the values will
            be stored in the pair otherwise the values will be stored in switched positions in the pair*/
            if (preferences[j][i] > preferences[i][j])
            {
                pairs[pair_count].winner = j;
                pairs[pair_count].loser = i;
                pair_count++;
            }
            else if (preferences[j][i] < preferences[i][j])
            {
                pairs[pair_count].winner = i;
                pairs[pair_count].loser = j;
                pair_count++;
            }
        }
    }
    return;
}

// Sort pairs in decreasing order by strength of victory
void sort_pairs(void)
{
    //backupPair allowed me to switch the values of the array
    pair backupPair;
    // TODO
    //j represents the lap of switching values in the pair array while i contains the values analyzed in the array
    for (int j = 0; j < pair_count; j++)
    {
        for (int i = j + 1; i < pair_count; i++)
        {
            //If the preference position is lower than the other pair then it will switch places
            if ((preferences[pairs[j].winner][pairs[j].loser]) < (preferences[pairs[i].winner][pairs[i].loser]))
            {
                backupPair = pairs[i];
                pairs[i] = pairs[j];
                pairs[j] = backupPair;
            }
        }
    }
    return;

}
// Lock pairs into the candidate graph in order, without creating cycles
void lock_pairs(void)
{
    // TODO Continue from here
    for (int i = 0; i < pair_count; i++)
    {
        //I analyze each pair and make it true
        locked[pairs[i].winner][pairs[i].loser] = true;
        //Then I check if it won't create a cycle
        for (int j = 0; j < i; j++)
        {
            /*I check if the supposed loser isn't the winner of a winner of another pair.
            If it is, then the pair will be locked as false*/
            if (locked[pairs[i].loser][pairs[j].winner] == true)
            {
                locked[pairs[i].winner][pairs[i].loser] = false;
            }
        }
    }
    return;
}

// Print the winner of the election
void print_winner(void)
{
    // TODO
    int winner = 0;
    bool foundWinner = false;
    //Finally we check all the locks and find the winner
    //i is the current candidate analyzed while j is the other candidates
    for (int i = 0; i < candidate_count; i++)
    {
        foundWinner = true;
        for (int j = 0; j < candidate_count; j++)
        {
            //If every j position didn't beat i then the winner will be i
            if (locked[j][i] == true && i != j)
            {
                foundWinner = false;
            }
        }
        if (foundWinner == true)
        {
            winner = i;
        }
    }
    printf("%s\n", candidates[winner]);
    return;
}