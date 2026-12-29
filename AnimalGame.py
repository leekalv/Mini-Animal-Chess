# Author: Kalvin Lee
# Github username: learningtocode270
# Date: 11/28/25
# Description: Welcome to the animal game! This program is a game where players try to capture the opponent's
# cuttlefish piece.
# Okapis slide and move orthogonally by up to 4 spaces and move diagonally one space.
# Wombats jump and move orthogonally and diagonally by 1.
# Kinkajou's jump and move diagonally 3 spaces or 1 space orthogonally.
# Cuttlefish slide and move diagonally 2 spaces or 1 space orthogonally.
# Sliding pieces may get blocked by friendly pieces, but jumping pieces can jump over other pieces.

class AnimalGame:
    """
    Main class that initializes the 7x7 game board, stores and updates turn order, receives user move commands
    validate moves, move pieces and capture opponent pieces, determine win conditions, track game state.
    This class communicated with the Piece subclasses for all moves and the board representation for updated game state.
    """
    def __init__(self):
        """initialize board with pieces, set game state, and set the current turn"""
        self._board = []
        for row in range(7):
            self._board.append([None, None, None, None, None, None, None])

        piece_setup = [Okapi, Wombat, Kinkajou, Cuttlefish, Kinkajou, Wombat, Okapi]
        for col in range(7):
            self._board[0][col] = piece_setup[col]('tangerine')
            self._board[6][col] = piece_setup[col]('amethyst')

        self._game_state = 'UNFINISHED'
        self._turn = 'tangerine'

    def get_game_state(self):
        """returns 'UNFINISHED', 'TANGERINE_WON', or 'AMETHYST_WON'"""
        return self._game_state

    def algebraic_to_coords(self, position):
        """Convert 'a1' to (0,0). The parameter is a position coordinate. This method returns (row,col): int tuple"""
        col_dict = {'a': 0, 'b': 1, 'c': 2, 'd': 3, 'e': 4, 'f': 5, 'g': 6}
        col = col_dict[position[0]]
        row = int(position[1]) - 1
        return (row, col)

    def make_move(self, start, end):
        """
        Attempt to move piece. Parameters are the starting position and the desired end position
        Returns True if the move is valid and applied, False otherwise
        """
        # Check game state
        status = self.get_game_state()
        if status != 'UNFINISHED':
            return False

        #Check if there is a piece at the start
        start_coord = self.algebraic_to_coords(start)
        end_coord = self.algebraic_to_coords(end)

        if not (0 <= end_coord[0] < 7 and 0 <= end_coord[1] < 7):
            return False

        piece = self._board[start_coord[0]][start_coord[1]]

        if piece is None:
            return False

        #Check if the piece belongs to the player
        if piece._color != self._turn:
            return False

        #Check if end coord contains friendly piece
        end_pos = self._board[end_coord[0]][end_coord[1]]
        if end_pos is not None and end_pos._color == self._turn:
            return False

        #Check if move is legal
        if not piece.legal_move(start_coord, end_coord, self._board):
            return False

        #Check if piece at end_pos is the cuttlefish
        if end_pos is not None and end_pos._piece_type == 'cuttlefish':
            if end_pos._color == 'tangerine':
                self._game_state = 'AMETHYST_WON'
            if end_pos._color == 'amethyst':
                self._game_state = 'TANGERINE_WON'

        #Execute move and switch turn
        self._board[end_coord[0]][end_coord[1]] = piece
        self._board[start_coord[0]][start_coord[1]] = None
        self.switch_turn()
        return True

    def switch_turn(self):
        """Switch turn based on current turn assignment"""
        if self._turn == 'tangerine':
            self._turn = 'amethyst'
        else:
            self._turn = 'tangerine'
        return True


class Piece:
    """
    base class for a game piece. This class will:
    store piece color, store piece type, validate moves, and help determine if the move is legal
    This will communicate with animalGame and each of the subclasses (okupi,wombat, kinkajou, cuttlefish)
    """

    def __init__(self, color, piece_type):
        """setup each piece with their color and piece_type"""
        self._color = color
        self._piece_type = piece_type


    def legal_move(self, start, end, board):
        """
        determine if move is legal for this piece. The parameters are the starting positon, end position, and
        full board so the piece can check of another piece is blocking
        Returns True if move is legal
        """
        pass

class Wombat(Piece):
    """
    moves orthogonally, jumping, distance 1
    communicates with animalGame for movement check
    """
    def __init__(self, color):
        """initialize Wombat with its color"""
        super().__init__(color, 'wombat')

    def legal_move(self, start, end, board):
        """Check Wombat-specific movement rules"""
        row_diff = abs(end[0] - start[0])
        col_diff = abs(end[1] - start[1])

        if row_diff <= 1 and col_diff <= 1 and (row_diff != 0 or col_diff != 0):
            return True
        return False

class Okapi(Piece):
    """
    moves orthogonally, sliding distance up to 4
    This class communicates with AnimalGame. Game will check with okapi to check if move is legal
    """
    def __init__(self, color):
        """initialize Okapi with its color"""
        super().__init__(color, 'okapi')

    def legal_move(self, start, end, board):
        """check okapi movement rules"""
        row_diff = abs(end[0] - start[0])
        col_diff = abs(end[1] - start[1])

        if row_diff == 1 and col_diff == 1:
            return True

        if (row_diff == 0 and 1 <= col_diff <= 4) or (1 <= row_diff <= 4 and col_diff == 0):
            if path_blocked(start, end, board) is False:
                return True
        return False

class Kinkajou(Piece):
    """moves diagonally 3 spaces, jumping communicates with AnimalGame for movement check"""
    def __init__(self, color):
        super().__init__(color, 'kinkajou')

    def legal_move(self, start, end, board):
        """check Kinkajou specific movement rules"""
        row_diff = abs(end[0] - start[0])
        col_diff = abs(end[1] - start[1])

        if (row_diff == 3 and col_diff == 3) or ((row_diff == 0 and col_diff == 1) or (row_diff == 1 and col_diff == 0)):
            return True
        return False

class Cuttlefish(Piece):
    """
    moves diagonally, sliding, distance 2. Can also move 1 orthogonally. If this is captured, the player loses
    Communicates with AnimalGame to check movement and trigger win condition
    """
    def __init__(self, color):
        """Initialize cuttlefish with color"""
        super().__init__(color, 'cuttlefish')

    def legal_move(self, start, end, board):
        row_diff = abs(end[0] - start[0])
        col_diff = abs(end[1] - start[1])

        if (row_diff == 1 and col_diff == 0) or (row_diff == 0 and col_diff == 1):
            return True

        if (row_diff == col_diff and 1 <= row_diff <= 2):
            if path_blocked(start, end, board) is False:
                return True
        return False


def path_blocked(start, end, board):
    """
    method to check if sliding pieces will be blocked by another piece
    returns True if blocked
    """
    #Move horizontally
    if start[0] == end[0]:
        row = start[0]
        start_col = min(start[1], end[1])
        end_col = max(start[1], end[1])

        for col in range(start_col + 1, end_col):
            if board[row][col] is not None:
                return True
    #Move vertically
    if start[1] == end[1]:
        col =  start[1]
        start_row = min(start[0], end[0])
        end_row = max(start[0], end[0])

        for row in range(start_row + 1, end_row):
            if board[row][col] is not None:
                return True

    #Move diagonally
    row_step = 0
    col_step = 0
    if start[0] != end[0] and start[1] != end[1]:
        if end[0] > start[0]:
            row_step = 1
        if end[0] < start[0]:
            row_step = -1
        if end[1] > start[1]:
            col_step = 1
        if end[1] < start[1]:
            col_step = -1

        row = start[0] + row_step
        col = start[1] + col_step

        while row != end[0] or col != end[1]:
            if board[row][col] is not None:
                return True
            row += row_step
            col += col_step

    return False
