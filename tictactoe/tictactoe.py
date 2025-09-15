"""
Tic Tac Toe Player
"""
# Here are the libraries used on the project
import math
import random
import copy

# This are the symbols used for playing
X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY], [EMPTY, EMPTY, EMPTY], [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    # xCounter is is used to check how many X pieces are on the board
    xCounter = 0
    # oCounter is is used to check how many O pieces are on the board
    oCounter = 0
    # This for searches troughout the entire board to see if
    for i in board:
        for j in i:
            if j == X:
                # If the piece is x then its counter increments
                xCounter += 1
            elif j == O:
                # If the piece is o then its counter increments
                oCounter += 1
    if xCounter <= oCounter:
        # The x player is the first to put pieces so if there are less or the same x pieces it is the turn of x
        return X
    else:
        return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    # The x array will hold all the positions of x where the player can make an action
    x = []
    # The y array will hold all the positions of x where the player can make an action
    y = []
    # The counter variables will have the position of the board.
    counterX = 0
    counterY = 0
    # This for will travel around all the board and check the x and y positions the player can make an action.
    for i in board:
        counterX = 0
        for j in i:
            if j == EMPTY:
                x.append(counterX)
                y.append(counterY)
            counterX += 1
        counterY += 1
    # The zip function puts together the x and y lists
    actionList = zip(y, x)
    # Then the tuples are turned into a list
    actionList = list(actionList)
    # Finally the actionList is returned
    return actionList


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    # First the result function makes a deep copy of the board to prevent modifyng the original one
    newBoard = copy.deepcopy(board)
    # Then the function checks if the action is a valid one by making sure there are no pieces
    if newBoard[action[0]][action[1]] != EMPTY:
        raise NameError("Ilegal Action Error " + str(action[0]) + "," + str(action[1]))
    # If the action is valid then the position is updated by the player's symbol
    if player(board) == O:
        newBoard[action[0]][action[1]] = O
    else:
        newBoard[action[0]][action[1]] = X
    return newBoard
    # raise NotImplementedError


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    # The function returns the symbol based on the utility number
    win = utility(board)
    if win == 1:
        return X
    elif win == -1:
        return O
    else:
        return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    # This for will check if the rows have the same symbol
    for j in board:
        if j[0] == j[1] and j[1] == j[2]:
            if j[0] != EMPTY:
                return True
    # This for will check if the colums have the same symbol
    for j in range(3):
        if board[0][j] == board[1][j] and board[1][j] == board[2][j]:
            if board[0][j] != EMPTY:
                return True
    # This condition checks diagonally
    if board[0][0] == board[1][1] and board[1][1] == board[2][2]:
        if board[1][1] != EMPTY:
            return True
    # This condition checks diagonally
    if board[0][2] == board[1][1] and board[1][1] == board[2][0]:
        if board[1][1] != EMPTY:
            return True
    # Finally it checks that the board is empty
    for j in board:
        for i in j:
            if i == EMPTY:
                return False
    # If the board is not empty and there is no winner, then the game is over
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    # The same logic from terminal is used in logic however it checks the player's symbol
    for j in board:
        if j[0] == j[1] and j[1] == j[2]:
            if j[0] == X:
                return 1
            elif j[0] == O:
                return -1
    for j in range(3):
        if board[0][j] == board[1][j] and board[1][j] == board[2][j]:
            if board[0][j] == X:
                return 1
            elif board[0][j] == O:
                return -1
    if board[0][0] == board[1][1] and board[1][1] == board[2][2]:
        if board[0][0] == X:
            return 1
        elif board[0][0] == O:
            return -1
    if board[0][2] == board[1][1] and board[1][1] == board[2][0]:
        if board[0][2] == X:
            return 1
        elif board[0][2] == O:
            return -1
    return 0


def minimum(board):
    # The minimum function is used in minmax to analyze the best situations
    v = math.inf
    # First it checks if the game is over
    if terminal(board):
        # If the game has ended the code returns the end result
        return utility(board)
    # First it copies the board
    newBoard = copy.deepcopy(board)
    # Analyzes each action's min values and checks what would be the best play to make
    for action in actions(newBoard):
        v = min(v, maximum(result(newBoard, action)))
    # Finally it return v
    return v


def maximum(board):
    # Maximum works the same as min but inverse
    v = -math.inf
    if terminal(board):
        return utility(board)
    newBoard = copy.deepcopy(board)
    for action in actions(newBoard):
        # Here it searches the max value of the play always making sure the opponent is playing as optimally
        v = max(v, minimum(result(newBoard, action)))
    return v


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    # First the function checks if the game is over
    if terminal(board):
        return None
    # If not it first gets the AI symbol since the player chooses to play as X or O
    playerSymbol = copy.deepcopy(player(board))
    # The newBoard will be each simulation of the game
    newBoard = copy.deepcopy(board)
    # The actionList are all the actions available to the player in the current state
    actionList = actions(newBoard)
    # Depending of the symbol is if the player will play min or max
    if playerSymbol == O:
        # O is the min variant
        minValuesList = []
        # For every action it searches the maximum value to see the worst case scenarios
        for i in actionList:
            newBoard = copy.deepcopy(board)
            newBoard = result(newBoard, i)
            minValuesList.append(maximum(newBoard))
        # With all the worst scenarios it searches for the best options it has
        minValue = min(minValuesList)
        # The finalActionList is to choose an option randomly for variety. Every time I played with the AI
        # it did the same things, it was predictable. So I randomized the safest moves for variety.
        finalActionList = []
        # The counter will be the position of the original action list
        counter = 0
        for i in minValuesList:
            # If the move has the same value as the best case scenario, add it to the list of safe actions
            if i == minValue:
                finalActionList.append(actionList[counter])
            counter += 1
        # Here is where the ai chooses a safe random move
        action = random.randint(0, len(finalActionList) - 1)
        return finalActionList[action]
    else:
        # Max works the same as min, but with some logic inversed
        maxValuesList = []
        for i in actionList:
            newBoard = copy.deepcopy(board)
            newBoard = result(newBoard, i)
            # Notably it analyzes the minimum scenarios, the worst case scenarios of maximum
            maxValuesList.append(minimum(newBoard))
        maxValue = max(maxValuesList)
        finalActionList = []
        counter = 0
        for i in maxValuesList:
            if i == maxValue:
                finalActionList.append(actionList[counter])
            counter += 1
        action = random.randint(0, len(finalActionList) - 1)
        return finalActionList[action]