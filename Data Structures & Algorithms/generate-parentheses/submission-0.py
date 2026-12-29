class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        opens = 0
        closes = 0
        def dfs(opens, closes, string):
            if opens == closes == n:
                res.append(string)
                return
            if opens > closes:
                dfs(opens, closes + 1, string + ")")
            if opens < n:
                dfs(opens + 1, closes, string + "(")
        dfs(0, 0, "")
        return res
