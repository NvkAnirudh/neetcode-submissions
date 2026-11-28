class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        open = 0
        close = 0
        res = []
        stack = []

        def dfs(open, close):
            if open == close == n:
                res.append(''.join(stack))
                return res
            
            if open < n:
                stack.append('(')
                dfs(open + 1, close)
                stack.pop()
            
            if close < open:
                stack.append(')')
                dfs(open, close + 1)
                stack.pop()
        
        dfs(open, close)
        return res
