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

class Othello:
    EMPTY = ' '
    board = [
        [EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY, 'W', 'B', EMPTY, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY, 'B', 'W', EMPTY, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY],
        ]

    players : dict = {}

    def __init__(self):
        players = {} 

    def make_move(board, key, move : Move):
        i = move.index[0]
        j = move.index[1]
        board[i][j] = key
        #print(move.flipD)
        for d in move.flipD:
            ii = i + d[0]
            jj = j + d[1]
            while board[ii][jj] != key:
                board[ii][jj] = key
                ii += d[0]
                jj += d[1]

    def get_legal_moves(board, key) -> list[Move]:
        l = len(board)
        out = []
        for i in range(l):
            for j in range(l):
                if board[i][j] == Othello.EMPTY:   
                    mv = Move((i, j), [])
                    for d in DIRECTIONS:
                        ii = i + d[0]
                        jj = j + d[1]
                        if not (0 <= ii < l and 0 <= jj < l) or board[ii][jj] == key or board[ii][jj] == Othello.EMPTY:
                            continue
                        while board[ii][jj] != key:
                            ii += d[0]
                            jj += d[1] 
                            if not (0 <= ii < l and 0 <= jj < l) or board[ii][jj] == Othello.EMPTY:
                                break
                            if board[ii][jj] == key:
                                mv.flipD.append(d)
                    if len(mv.flipD) > 0:
                        out.append(mv)
        return out
                    
    def get_winner(board):
        k = {}
        for i in board:
            for j in i:
                pass
    
    def is_terminal(board):
        for i in board:
            for j in i:
                if j == Othello.EMPTY:
                    return False
        return True

class Move:
    index : tuple[int, int]
    flipD : list[tuple[int, int]]

    def __init__(self, index : tuple[int, int], flipD : list[tuple[int, int]]):
        self.index = index
        self.flipD = flipD
