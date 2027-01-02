class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        row = len(board)
        cols = len(board[0])
        visited = set()

        def helper(i, r, c):
            if i == len(word):                            # all letters matched
                return True
            if r < 0 or c < 0 or r >= row or c >= cols:   # off the board
                return False
            if (r, c) in visited:                         # already used
                return False
            if board[r][c] != word[i]:                    # wrong letter
                return False

            visited.add((r, c))                           # mark
            found = (helper(i + 1, r + 1, c) or
                     helper(i + 1, r - 1, c) or
                     helper(i + 1, r, c + 1) or
                     helper(i + 1, r, c - 1))             # move
            visited.remove((r, c))                        # unmark
            return found

        for r in range(row):                              # try every starting cell
            for c in range(cols):
                if helper(0, r, c):
                    return True

        return False