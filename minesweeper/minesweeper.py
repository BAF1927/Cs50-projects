import itertools
import random


class Minesweeper:
    """
    Minesweeper game representation
    """

    def __init__(self, height=8, width=8, mines=8):
        # Set initial width, height, and number of mines
        self.height = height
        self.width = width
        self.mines = set()

        # Initialize an empty field with no mines
        self.board = []
        for i in range(self.height):
            row = []
            for j in range(self.width):
                row.append(False)
            self.board.append(row)

        # Add mines randomly
        while len(self.mines) != mines:
            i = random.randrange(height)
            j = random.randrange(width)
            if not self.board[i][j]:
                self.mines.add((i, j))
                self.board[i][j] = True

        # At first, player has found no mines
        self.mines_found = set()

    def print(self):
        """
        Prints a text-based representation
        of where mines are located.
        """
        for i in range(self.height):
            print("--" * self.width + "-")
            for j in range(self.width):
                if self.board[i][j]:
                    print("|X", end="")
                else:
                    print("| ", end="")
            print("|")
        print("--" * self.width + "-")

    def is_mine(self, cell):
        i, j = cell
        return self.board[i][j]

    def nearby_mines(self, cell):
        """
        Returns the number of mines that are
        within one row and column of a given cell,
        not including the cell itself.
        """

        # Keep count of nearby mines
        count = 0

        # Loop over all cells within one row and column
        for i in range(cell[0] - 1, cell[0] + 2):
            for j in range(cell[1] - 1, cell[1] + 2):
                # Ignore the cell itself
                if (i, j) == cell:
                    continue

                # Update count if cell in bounds and is mine
                if 0 <= i < self.height and 0 <= j < self.width:
                    if self.board[i][j]:
                        count += 1

        return count

    def won(self):
        """
        Checks if all mines have been flagged.
        """
        return self.mines_found == self.mines


class Sentence:
    """
    Logical statement about a Minesweeper game
    A sentence consists of a set of board cells,
    and a count of the number of those cells which are mines.
    """

    def __init__(self, cells, count):
        self.cells = set(cells)
        self.count = count

    def __eq__(self, other):
        return self.cells == other.cells and self.count == other.count

    def __str__(self):
        return f"{self.cells} = {self.count}"

    def known_mines(self):
        """
        Returns the set of all cells in self.cells known to be mines.
        """
        # First the program creates a mineCells set
        mineCells = set()
        # Then it creates the allCells variables for analysis
        allCells = self.cells
        # If the mine counter is the same as the length of the cells and it is not 0 then all cells are mines
        if self.count == len(allCells) and (self.count != 0):
            # Each mine will be  added to the set
            for i in allCells:
                mineCells.add(i)
        # Then it will return the mineCells
        return mineCells
        # raise NotImplementedError

    def known_safes(self):
        """
        Returns the set of all cells in self.cells known to be safe.
        """
        # known_safes implements the same logic as known_mines()
        safeCells = set()
        # If the minecells count is 0, then all the cells are safes and will be added to the safeCells set.
        if self.count == 0:
            for i in self.cells:
                safeCells.add(i)
        return safeCells
        raise NotImplementedError

    def mark_mine(self, cell):
        """
        Updates internal knowledge representation given the fact that
        a cell is known to be a mine.
        """
        # If the cell is in the cell radius,
        if cell in self.cells:
            # The cell is removed from the sentence
            self.cells.remove(cell)
            # And the mine counter is reduced
            self.count -= 1
        # raise NotImplementedError

    def mark_safe(self, cell):
        """
        Updates internal knowledge representation given the fact that
        a cell is known to be safe.
        """
        # IF the cell is in the radius, it is just removed
        if cell in self.cells:
            self.cells.remove(cell)
        # raise NotImplementedError


class MinesweeperAI:
    """
    Minesweeper game player
    """

    def __init__(self, height=8, width=8):
        # Set initial height and width
        self.height = height
        self.width = width

        # Keep track of which cells have been clicked on
        self.moves_made = set()

        # Keep track of cells known to be safe or mines
        self.mines = set()
        self.safes = set()

        # List of sentences about the game known to be true
        self.knowledge = []

    def mark_mine(self, cell):
        """
        Marks a cell as a mine, and updates all knowledge
        to mark that cell as a mine as well.
        """
        # First the cell is added to the mine cells
        self.mines.add(cell)
        # And for each sentence the cell is found it is also marked as a mine
        for sentence in self.knowledge:
            sentence.mark_mine(cell)

    def mark_safe(self, cell):
        """
        Marks a cell as safe, and updates all knowledge
        to mark that cell as safe as well.
        """
        # First the cell is added to the safe cells
        self.safes.add(cell)
        # And for each sentence the cell is found it is also marked as a safe
        for sentence in self.knowledge:
            sentence.mark_safe(cell)

    def add_knowledge(self, cell, count):
        """
        Called when the Minesweeper board tells us, for a given
        safe cell, how many neighboring cells have mines in them.

        This function should:
            1) mark the cell as a move that has been made
            2) mark the cell as safe
            3) add a new sentence to the AI's knowledge base
               based on the value of `cell` and `count`
            4) mark any additional cells as safe or as mines
               if it can be concluded based on the AI's knowledge base
            5) add any new sentences to the AI's knowledge base
               if they can be inferred from existing knowledge
        """
        # First the code marks the cell as a move that has been made
        self.moves_made.add(cell)
        # Then it marks it as safe because otherwise the game is over
        self.mark_safe(cell)
        # Radius cells are the cells around the move made.
        radiusCells = []
        # The radius is from one space down to one space up.
        for i in range(-1, 2):
            # The second value in range is not included
            for j in range(-1, 2):
                # i and j must not be 0 because that would include the original cell
                if (i, j) != (0, 0):
                    newCell = (i + cell[0], j + cell[1])
                    # Another thing the code checks that the cell is within the limits of the board
                    if (newCell[0] >= 0 and newCell[0] < self.height) and (
                        newCell[1] >= 0 and newCell[1] < self.width
                    ):
                        # Then it checks the new cell is not already marked as safe or a move made
                        if newCell not in self.moves_made and newCell not in self.safes:
                            # Finally if the radius cell is known to be a mine it is removed and the counter is decreased
                            if newCell in self.mines:
                                count -= 1
                            else:
                                # If the cell passes all the conditions, then it is added to the radius cells
                                radiusCells.append(newCell)
        # Once all the radius cells are gathered, the sentence is added to the knowledge.
        self.knowledge.append(Sentence(radiusCells, count))
        # The following variable verifies if new data is found with the current knowledge
        newData = True
        # The following while updates the knowledge until there is no longer new data
        while newData:
            # In the beginning there is no sign of new data
            newData = False
            # The newSentences list will hold all the new information found to later be included in the knowledge
            newSentences = []
            # The newSafeSpots will tell newData if safe spots were found
            newSafeSpots = False
            # The newMineSpots will tell newData if mine spots were found
            newMineSpots = False
            # For every sentence in knowledge
            for sentence in self.knowledge:
                # The sentence will check if there are safe spots
                if len(sentence.known_safes()) > 0:
                    # If there are, then the spots will be marked as safe
                    for safeSpot in sentence.known_safes():
                        self.mark_safe(safeSpot)
                        # Also the variable newSafeSpots will be true
                        newSafeSpots = True
                # The sentence will check if there are mine spots
                if len(sentence.known_mines()) > 0:
                    # If there are, then the spots will be marked as mines
                    for mineSpot in sentence.known_mines():
                        self.mark_mine(mineSpot)
                        # Also the variable newMineSpots will be true
                        newMineSpots = True
                # Once the sentence evaluates itself, it compares with data of other sentences
                for secondSentence in self.knowledge:
                    # If the sentences are not duplicates of each others, then they can be compared
                    if secondSentence != sentence:
                        # The variables of sentenceCells will be used to check if one set is a subset of the other
                        sentenceCells = sentence.cells
                        secondSentenceCells = secondSentence.cells
                        # If a sentence is a subset of another
                        if sentenceCells.issubset(secondSentenceCells):
                            # Then the different cells will be saved
                            differentCells = secondSentenceCells.difference(
                                sentenceCells
                            )
                            # The difference of the counters will be taken
                            newCounter = secondSentence.count - sentence.count
                            # And a new Sentence will be formulated
                            sentence = Sentence(differentCells, newCounter)
                            # If the sentence is not found in knowledge nor in the new sentences, then it is a new knowledge
                            if (
                                sentence not in self.knowledge
                                and sentence not in newSentences
                            ):
                                newSentences.append(sentence)
                        elif secondSentenceCells.issubset(sentenceCells):
                            differentCells = sentenceCells.difference(
                                secondSentenceCells
                            )
                            newCounter = sentence.count - secondSentence.count
                            sentence = Sentence(differentCells, newCounter)
                            if (
                                sentence not in self.knowledge
                                and sentence not in newSentences
                            ):
                                newSentences.append(sentence)
            # Knowledge is added after iterating it, because it may cause errors
            for i in newSentences:
                # All the new sentences are included into the knowledge
                self.knowledge.append(i)
            # If new knowledge was found then new data is true and should be evaluated again
            if len(newSentences) > 0 or newSafeSpots or newMineSpots:
                newData = True

    def make_safe_move(self):
        """
        Returns a safe cell to choose on the Minesweeper board.
        The move must be known to be safe, and not already a move
        that has been made.

        This function may use the knowledge in self.mines, self.safes
        and self.moves_made, but should not modify any of those values.
        """
        # First the function stores all the safe moves that haven't been made
        safeMoves = self.safes.difference(self.moves_made)
        # Then it also evades the known mines. It is mostly for caution.
        safeMoves = safeMoves.difference(self.mines)
        # The set is later transform into an iterable list
        safeMoves = list(safeMoves)
        # If its length is greater than 0, then there is a safe move
        if len(safeMoves) > 0:
            # The first safe move is returned
            return safeMoves[0]
        # If there is no safe move, None is returned
        return None

    def make_random_move(self):
        """
        Returns a move to make on the Minesweeper board.
        Should choose randomly among cells that:
            1) have not already been chosen, and
            2) are not known to be mines
        """
        # allMoves is a set that contains all the possible moves that can be made from the board
        allMoves = set()
        # It involves on iterating on the height and the width
        for i in range(0, self.height):
            for j in range(0, self.width):
                allMoves.add((i, j))
        # The possibleMoves is a list that contains all the moves that haven't been made and that aren't mines
        possibleMoves = allMoves.difference(self.moves_made)
        possibleMoves = possibleMoves.difference(self.mines)
        possibleMoves = list(possibleMoves)
        # If there is more than a possible move then the code returns a random move
        if len(possibleMoves) > 0:
            randomNumber = random.randrange(0, len(possibleMoves))
            return possibleMoves[randomNumber]
        else:
            # Otherwise it returns none
            return None
