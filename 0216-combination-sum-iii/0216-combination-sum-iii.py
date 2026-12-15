class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        ans = []
        def rec(n,k,i,summ,soln):
            nonlocal ans
            if summ==n and len(soln)==k:
                
                ans.append(soln[:])
                return False

            if i>9:
                return False

            if len(soln)>k:
                return False

            soln.append(i)
            rec(n,k,i+1,summ+i,soln)
            soln.pop()
            rec(n,k,i+1,summ,soln)

        rec(n,k,1,0,[])
        return ans