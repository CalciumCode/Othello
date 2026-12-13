from game import Othello, Move
import copy

DIRECTIONS = [
    (-1, 1),
    (0, 1),
    (1, 1),
    (1, 0),
    (1, -1),
    (0, -1),
    (1, -1),
    (-1, -1),
    (-1, 0),
]

class KMiniMax:
    MAXDEPTH = 3
    WEIGHT_WIN = 1000
    WEIGHT_LOSS = 1000
    WEIGHT_MATRIX = [
    [ 100, -20,  10,   5,   5,  10, -20,  100],
    [ -20, -50,  -2,  -2,  -2,  -2, -50,  -20],
    [  10,  -2,   1,   1,   1,   1,  -2,   10],
    [   5,  -2,   1,   0,   0,   1,  -2,    5],
    [   5,  -2,   1,   0,   0,   1,  -2,    5],
    [  10,  -2,   1,   1,   1,   1,  -2,   10],
    [ -20, -50,  -2,  -2,  -2,  -2, -50,  -20],
    [ 100, -20,  10,   5,   5,  10, -20,  100],
    ]

    def __init__(self, gkey, game: Othello):
        self.game = game
        self.key = gkey
        self.name = "KMiniMax"

    def get_score(self, board) -> int:
        scr = 0
        for i in range(len(board)):
            for j in range(len(board)):
                if board[i][j] == self.key:
                    scr += self.WEIGHT_MATRIX[i][j]
                elif board[i][j] != Othello.EMPTY:
                     scr -= self.WEIGHT_MATRIX[i][j]

        return scr

    def chose_move(self):
        best_move : Move = None
        best_score = -float('inf')
        for move in Othello.get_legal_moves(self.game.board, key=self.key):
            b = copy.deepcopy(self.game.board)
            Othello.make_move(b, self.key, move)
            score = self.minimax(b, maxing= False, depth=0)

            if score > best_score:
                best_score = score
                best_move = move

        if best_move != None:
            Othello.make_move(self.game.board, self.key, best_move)

    def minimax(self, board : list[list], maxing: bool, depth: int) -> int:
        ms = Othello.get_legal_moves(board, self.key)

        if Othello.is_terminal(board):
            if Othello.get_winner(board) == self.key:
                return self.WEIGHT_WIN - depth
            else:
                return depth - self.WEIGHT_LOSS
        else:
            if len(ms) < 1:
                return self.minimax(board, not maxing, depth + 1)
               
        if depth >= self.MAXDEPTH:
                return self.get_score(board) - depth
        
        if maxing:
            best_score = -float('inf')
            for m in ms: 
                b = copy.deepcopy(board)
                self.game.make_move(b, self.key, m)
                s = self.minimax(b, False, depth + 1)
                if s > best_score:
                    best_score = s
            return best_score

        else:
            best_score = float('inf')
            for m in ms:
                b = copy.deepcopy(board)
                Othello.make_move(b, self.key, m)
                s = self.minimax(b, True, depth + 1)
                if s < best_score:
                    best_score = s
            return best_score
