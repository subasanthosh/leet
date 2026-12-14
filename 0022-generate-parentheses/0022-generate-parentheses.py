class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        
        def rec(n,s = "",open=0,close=0):
            if len(s)==2*n:
                ans.append(s)
                return

            if open<n:
                rec(n,s+'(',open+1,close)
            
            if close<open:
                rec(n,s+')',open,close+1)

        ans = []
        rec(n)
        return ans