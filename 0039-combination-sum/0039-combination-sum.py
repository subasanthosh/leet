class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        ans = []
        def rec(arr,t,i,summ,soln):
            nonlocal ans
            if summ==t:
                print(soln)
                ans.append(soln[:])
                return False

            if summ>t:
                return False

            for x in range(i,len(arr)):
                soln.append(arr[x])

                rec(arr,t,x,summ+arr[x],soln)

                soln.pop()
        

        rec(candidates,target,0,0,[])
        return ans