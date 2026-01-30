import random

class Board:
    def __init__(self, size=8, mines=10):
        self.size = size
        self.mines = mines
        self.board = [[0]*size for _ in range(size)]

    def generate_mines(self):
        positions = random.sample(range(self.size*self.size), self.mines)
        for pos in positions:
            r, c = divmod(pos, self.size)
            self.board[r][c] = -1
