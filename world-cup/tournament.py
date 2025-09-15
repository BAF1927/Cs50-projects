# Simulate a sports tournament

import csv
import sys
import random

# Number of simluations to run
N = 1000


def main():

    # Ensure correct usage
    if len(sys.argv) != 2:
        sys.exit("Usage: python tournament.py FILENAME")
    teams = []
    # First the code opens the file with the list of teams and matches won
    with open(sys.argv[1]) as myFile:
        # While the file is opened the readerObject should gather the information inside the file
        readerObject = csv.DictReader(myFile)
        # TODO: Read teams into memory from file
        # For each row of the file the teams list will store each dictionary
        for row in readerObject:
            row["rating"] = int(row["rating"])
            teams.append(row)
    counts = {}
    # TODO: Simulate N tournaments and keep track of win counts
    # Thanks to the range function the code will run 1000 times
    for i in range(N):
        # The winner variable will store the winner of each simulated tournament
        winner = simulate_tournament(teams)
        # If the winner exists in the counts table, then its win counter should increment by one
        if winner in counts:
            counts[winner] += 1
        # Otherwise a new counter should be created for the respective team
        else:
            counts[winner] = 1

        # Print each team's chances of winning, according to simulation
    for team in sorted(counts, key=lambda team: counts[team], reverse=True):
        print(f"{team}: {counts[team] * 100 / N:.1f}% chance of winning")


def simulate_game(team1, team2):
    """Simulate a game. Return True if team1 wins, False otherwise."""
    rating1 = team1["rating"]
    rating2 = team2["rating"]
    probability = 1 / (1 + 10 ** ((rating2 - rating1) / 600))
    return random.random() < probability


def simulate_round(teams):
    """Simulate a round. Return a list of winning teams."""
    winners = []

    # Simulate games for all pairs of teams
    for i in range(0, len(teams), 2):
        if simulate_game(teams[i], teams[i + 1]):
            winners.append(teams[i])
        else:
            winners.append(teams[i + 1])

    return winners


def simulate_tournament(teams):
    """Simulate a tournament. Return name of winning team."""
    # TODO
    # The simulate_tournament will run multiple round simulations until there is only one winner
    while len(teams) > 1:
        teams = simulate_round(teams)
    # Once the winner is determined the code will return the team's name;
    return teams[0]["team"]


if __name__ == "__main__":
    main()