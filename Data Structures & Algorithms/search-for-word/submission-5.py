class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # board coord: [y][x]
        res = False
        restore = []
        def dfs(i, y, x):
            if i > len(word) - 1:
                # res = True
                return True
            
            if y > len(board) - 1 or y < 0 or x < 0 or x > len(board[y]) - 1 or board[y][x] != word[i]:
                return False

            # print(word[i], i)
            if board[y][x] == word[i]:
                tmp = board[y][x]
                board[y][x] = board[y][x] + '_'
                found = dfs(i + 1, y - 1, x) or dfs(i + 1, y + 1, x) or dfs(i + 1, y, x - 1) or dfs(i + 1, y, x + 1)
                board[y][x] = tmp
                return found

        # Find the seeds (where to start)
        for r in range(len(board)):
            for c in range(len(board[r])):
                if board[r][c] == word[0]:
                    res = res or dfs(0, r, c)
        
        return res


