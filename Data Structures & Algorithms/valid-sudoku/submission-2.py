class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = {}

        for r in range(9):
            for c in range(9):
                d = board[r][c]
                if d == '.':
                    continue
                
                b = (r // 3, c // 3)

                if d in rows[r] or d in cols[c] or d in boxes.get(b, set()):
                    return False
                
                rows[r].add(d)
                cols[c].add(d)
                boxes.setdefault(b, set()).add(d)
        return True
