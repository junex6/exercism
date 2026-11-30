from collections import deque

class ConnectGame:
    def __init__(self, board):
        self.grid = [line.strip().split() for line in board.splitlines()]
        self.rows = len(self.grid)
        self.cols = len(self.grid[0])

    def _get_neighbors(self, row, col):
        player = self.grid[row][col]
        
        directions = [
            (-1, 0), (-1, 1),   # Top-left, Top-right
            (0, -1),  (0, 1),   # Left, Right
            (1, -1),  (1, 0)    # Bottom-left, Bottom-right
        ]
        
        neighbors = []
        for dr, dc in directions:
            nr, nc = row+dr, col+dc
            if 0 <= nr < self.rows and 0 <= nc < self.cols and self.grid[nr][nc] == player:
                neighbors.append((nr, nc))
                
        return neighbors

    def _has_path(self, player):
        # Tracks coordinates in a queue to explore in FIFO order
        queue = deque()         
        # Stores (r, c) tuples already queued in a set to avoid revisiting
        visited = set()

        # Player O plays from top to bottom
        if player == "O":
            for c in range(self.cols):
                if self.grid[0][c] == "O":
                    queue.append((0, c))
                    visited.add((0, c))
        # Player X plays from left to right
        elif player == "X":
            for r in range(self.rows):
                if self.grid[r][0] == "X":
                    queue.append((r, 0))
                    visited.add((r, 0))

        while queue:
            # Pop the current coordinate
            r, c = queue.popleft()

            # Check if the opposite edge is reached
            if player == "O" and r == self.rows - 1:
                return True
            if player == "X" and c == self.cols - 1:
                return True

            # Add unvisited same-player neighbors to queue
            for nr, nc in self._get_neighbors(r, c):
                if (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append((nr, nc))

        # Exit if the queue empties
        return False
    
    def get_winner(self):
        if self._has_path("O"):
            return "O"
        if self._has_path("X"):
            return "X"
        return ""
