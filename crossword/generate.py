import sys

from crossword import *


class CrosswordCreator:
    def __init__(self, crossword):
        """
        Create new CSP crossword generate.
        """
        self.crossword = crossword
        self.domains = {
            var: self.crossword.words.copy() for var in self.crossword.variables
        }

    def letter_grid(self, assignment):
        """
        Return 2D array representing a given assignment.
        """
        letters = [
            [None for _ in range(self.crossword.width)]
            for _ in range(self.crossword.height)
        ]
        for variable, word in assignment.items():
            direction = variable.direction
            for k in range(len(word)):
                i = variable.i + (k if direction == Variable.DOWN else 0)
                j = variable.j + (k if direction == Variable.ACROSS else 0)
                letters[i][j] = word[k]
        return letters

    def print(self, assignment):
        """
        Print crossword assignment to the terminal.
        """
        letters = self.letter_grid(assignment)
        for i in range(self.crossword.height):
            for j in range(self.crossword.width):
                if self.crossword.structure[i][j]:
                    print(letters[i][j] or " ", end="")
                else:
                    print("█", end="")
            print()

    def save(self, assignment, filename):
        """
        Save crossword assignment to an image file.
        """
        from PIL import Image, ImageDraw, ImageFont

        cell_size = 100
        cell_border = 2
        interior_size = cell_size - 2 * cell_border
        letters = self.letter_grid(assignment)

        # Create a blank canvas
        img = Image.new(
            "RGBA",
            (self.crossword.width * cell_size, self.crossword.height * cell_size),
            "black",
        )
        font = ImageFont.truetype("assets/fonts/OpenSans-Regular.ttf", 80)
        draw = ImageDraw.Draw(img)

        for i in range(self.crossword.height):
            for j in range(self.crossword.width):
                rect = [
                    (j * cell_size + cell_border, i * cell_size + cell_border),
                    (
                        (j + 1) * cell_size - cell_border,
                        (i + 1) * cell_size - cell_border,
                    ),
                ]
                if self.crossword.structure[i][j]:
                    draw.rectangle(rect, fill="white")
                    if letters[i][j]:
                        _, _, w, h = draw.textbbox((0, 0), letters[i][j], font=font)
                        draw.text(
                            (
                                rect[0][0] + ((interior_size - w) / 2),
                                rect[0][1] + ((interior_size - h) / 2) - 10,
                            ),
                            letters[i][j],
                            fill="black",
                            font=font,
                        )

        img.save(filename)

    def solve(self):
        """
        Enforce node and arc consistency, and then solve the CSP.
        """
        self.enforce_node_consistency()
        self.ac3()
        return self.backtrack(dict())

    def enforce_node_consistency(self):
        """
        Update `self.domains` such that each variable is node-consistent.
        (Remove any values that are inconsistent with a variable's unary
         constraints; in this case, the length of the word.)
        """
        # The deleteList is for deleting the values after obtaining them trought the loop
        deleteList = []
        lastItem = ""
        # First the code gets all the variables of the crossword
        for i in self.crossword.variables:
            # Then it loops each element of the domain of the variable
            for j in self.domains[i]:
                # If the lengths of the variable and the domain don't match, then its cordinates in the dictonary are stored
                if i.length != len(j):
                    # The element isn't deleted since it is looping trough the dictionary.
                    deleteList.append((i, j))
            lastItem = i
        # Here all the elements in the dictionary are deleted
        for i in deleteList:
            self.domains[i[0]].remove(i[1])

    def revise(self, x, y):
        """
        Make variable `x` arc consistent with variable `y`.
        To do so, remove values from `self.domains[x]` for which there is no
        possible corresponding value for `y` in `self.domains[y]`.

        Return True if a revision was made to the domain of `x`; return
        False if no revision was made.
        """
        # First the code sets revised to false
        revised = False
        # Then it creates the delete elements list
        deleteList = []
        # The coordinates are important to see if x overlaps with y
        coordinates = self.crossword.overlaps[x, y]
        # If there are coordinates, then there is a binary constraint
        if coordinates != None:
            # All words in the x domain will be evaluated with all y values of the domains
            for wordX in self.domains[x]:
                # Safe will indicate if the word in the x domain wont be eliminated
                safe = False
                for wordY in self.domains[y]:
                    # If the wordX and wordY have the same letter in the same coordinate, then the word is safe.
                    if wordX[coordinates[0]] == wordY[coordinates[1]]:
                        safe = True
                # If the word of the x domain doesn't match any words, then it is deleted.
                if safe == False:
                    deleteList.append(wordX)
            # Since elements can't be deleted troghout loops, they are eliminated in its own loop
            for i in deleteList:
                self.domains[x].remove(i)
                revised = True
        # print(revised)
        return revised

    def ac3(self, arcs=None):
        """
        Update `self.domains` such that each variable is arc consistent.
        If `arcs` is None, begin with initial list of all arcs in the problem.
        Otherwise, use `arcs` as the initial list of arcs to make consistent.

        Return True if arc consistency is enforced and no domains are empty;
        return False if one or more domains end up empty.
        """
        # First the code gets the list of variables obtained by the domains list keys
        variables = self.crossword.variables
        # If there is an arcs list, then the queue becomes the arcs list
        if arcs != None:
            queue = arcs
        else:
            queue = []
            # Otherwise the queue is a list of all the binary constraints
            for i in self.crossword.variables:
                for j in self.crossword.variables:
                    # If the variables compared arent the same and they overlap, then there is a binary constraint
                    if i != j and self.crossword.overlaps[i, j] != None:
                        queue.append((i, j))
        # While there is  a queue the variables will be revised
        while len(queue) != 0:
            # quedElement is the current overlap evaluated
            quedElement = queue[0]
            # The overlap is then deleted from the list
            queue.pop(0)
            # If the constraint was revised then the arc can have a domain or not
            if self.revise(quedElement[0], quedElement[1]):
                # If the arc doesn't have a domain then it returns false
                if len(self.domains[quedElement[0]]) == 0:
                    # print("False")
                    return False
                # Otherwise more elements are qued
                for j in variables:
                    if (
                        quedElement[0] != j
                        and quedElement[1] != j
                        and self.crossword.overlaps[quedElement[0], j] != None
                    ):
                        queue.append((j, quedElement[0]))
        # If all arcs have domains then it returns true
        return True

    def assignment_complete(self, assignment):
        """
        Return True if `assignment` is complete (i.e., assigns a value to each
        crossword variable); return False otherwise.
        """
        # First the variable is set to true
        complete = True
        # If any value in the assignment is None then the complete should return false
        for i in assignment:
            if assignment[i] == None:
                complete = False
        return complete
        # raise NotImplementedError

    def consistent(self, assignment):
        """
        Return True if `assignment` is consistent (i.e., words fit in crossword
        puzzle without conflicting characters); return False otherwise.
        """
        # Length CHECK: Evaluate the lengths of the variables
        for i in assignment:
            if assignment[i] != None:
                if len(assignment[i]) != i.length:
                    return False
                # Overlaping check with neighbor variables
                for j in self.crossword.neighbors(i):
                    # If the assigment of the neighbors is none then the word is functional
                    if assignment[j] != None:
                        # Otherwise the overlap is evaluated
                        coordinates = self.crossword.overlaps[i, j]
                        # If the words don't have the same characters, then the word is false
                        if (
                            assignment[i][coordinates[0]]
                            != assignment[j][coordinates[1]]
                        ):
                            return False
                # Distinct check with each variable
                for j in assignment:
                    # If the values of two different variables are the same, then it is false
                    if assignment[j] != None and j != i:
                        if assignment[j] == assignment[i]:
                            return False
        # If the value passes all conditions, then it is True
        return True
        # raise NotImplementedError

    def order_domain_values(self, var, assignment):
        """
        Return a list of values in the domain of `var`, in order by
        the number of values they rule out for neighboring variables.
        The first value in the list, for example, should be the one
        that rules out the fewest values among the neighbors of `var`.
        """
        # unorderedList will be a list of tuples with the words and the number of eliminated values by that word
        unorderedList = []
        # For every word in the domain, the number of eliminated choices will be obtained
        for word in self.domains[var]:
            # Every word starts in 0
            eliminateChoices = 0
            # The words only affect neighbors.
            for j in self.crossword.neighbors(var):
                # If the assignment hasn't be done then the word can eliminate choices
                if assignment[j] == None:
                    # Then the coordinates of the letters are obtained
                    coordinates = self.crossword.overlaps[var, j]
                    # For every word in the other variable's domain, it eliminates the one's whos letters don't match
                    for word2 in self.domains[j]:
                        # If the word evaluated eliminates a possibility, the value increases.
                        if word[coordinates[0]] != word2[coordinates[1]]:
                            eliminateChoices += 1
            # Finally the tupple is added to the list
            unorderedList.append((word, eliminateChoices))
        # Once the list is complete then the list is ordered
        for i in range(len(unorderedList) - 1):
            # Used a bubble sort to solve the sorting problem
            for j in range(i + 1, len(unorderedList)):
                if unorderedList[i][1] > unorderedList[j][1]:
                    swaped = unorderedList[i]
                    unorderedList[i] = unorderedList[j]
                    unorderedList[j] = swaped
        # After the tuples are ordered by length, the values are inserted in a list
        orderedValues = []
        for i in unorderedList:
            orderedValues.append(i[0])
        # Finally the list is returned
        return orderedValues
        # raise NotImplementedError

    def select_unassigned_variable(self, assignment):
        """
        Return an unassigned variable not already part of `assignment`.
        Choose the variable with the minimum number of remaining values
        in its domain. If there is a tie, choose the variable with the highest
        degree. If there is a tie, any of the tied variables are acceptable
        return values.
        """
        # Get empty Variables
        emptyVariableList = []
        # For each variable in assignment
        for i in assignment:
            # If the variable hasn't been assigned
            if assignment[i] == None:
                # The variable is added to a list
                emptyVariableList.append((i, len(self.domains[i])))
        # With a complete list the element with lowest domain length and most neighbors is selected
        lowerLength = emptyVariableList[0][1]
        mostNeighbors = -1
        selectedVariable = emptyVariableList[0][0]
        # The empty variables are looped
        for i in emptyVariableList:
            # If a lower Length is achived
            if lowerLength > i[1]:
                # Then the most neighbors  and the lowerLength values are modified
                lowerLength = i[1]
                mostNeighbors = len(self.crossword.neighbors(i[0]))
                selectedVariable = i[0]
            # If the variables domains have the same length
            elif lowerLength == i[1]:
                # Then the one with the most neighbors is maintained
                if len(self.crossword.neighbors(i[0])) > mostNeighbors:
                    mostNeighbors = len(self.crossword.neighbors(i[0]))
                    selectedVariable = i[0]
        # Finally the selected variable is returned
        return selectedVariable

    def backtrack(self, assignment):
        """
        Using Backtracking Search, take as input a partial assignment for the
        crossword and return a complete assignment if possible to do so.

        `assignment` is a mapping from variables (keys) to words (values).

        If no assignment is possible, return None.
        """
        # If the assignment is empty
        if len(assignment) == 0:
            # Then the assignment is created with all the variables
            for i in self.crossword.variables:
                assignment[i] = None
        # If the assignment is complete, then it is returned
        if self.assignment_complete(assignment):
            return assignment
        # An unassigned variable is selected
        var = self.select_unassigned_variable(assignment)
        # Then the values are ordered
        orderedValues = self.order_domain_values(var, assignment)
        # Each value will be tested
        for value in orderedValues:
            assignment[var] = value
            # If the value is consistent then it will backtrack again
            if self.consistent(assignment):
                result = self.backtrack(assignment)
                # If the result from backtracking is not none, then the assignment was a success
                if result != None:
                    return result
            # If the value is not consistent then that assignment is emptied
            assignment[var] = None
        # In the end if no result is returned, then the value returned is None
        return None
        raise NotImplementedError


def main():
    # Check usage
    if len(sys.argv) not in [3, 4]:
        sys.exit("Usage: python generate.py structure words [output]")

    # Parse command-line arguments
    structure = sys.argv[1]
    words = sys.argv[2]
    output = sys.argv[3] if len(sys.argv) == 4 else None

    # Generate crossword
    crossword = Crossword(structure, words)
    creator = CrosswordCreator(crossword)
    assignment = creator.solve()

    # Print result
    if assignment is None:
        print("No solution.")
    else:
        creator.print(assignment)
        if output:
            creator.save(assignment, output)


if __name__ == "__main__":
    main()
