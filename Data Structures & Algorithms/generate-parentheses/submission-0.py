class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        # self.openCount = 0
        # self.closeCount = 0
        # p is the current set of parathesis'
        # b is the parathesis to be added
        def dfs(p, b, openCount, closeCount):
            if b == '(':
                openCount += 1
                p += '('

            if b == ')':
                closeCount += 1
                p += ')'

            if openCount < n:
                print('dfs: ', p, '(', openCount, closeCount)
                dfs(p, '(', openCount, closeCount)

            if closeCount < openCount:
                print('dfs: ', p, ')', openCount, closeCount)
                dfs(p, ')', openCount, closeCount)

            if closeCount == n:
                print('base case', closeCount, p)
                res.append(p)
                return

        dfs('', '(', 0, 0)
        return res
            
