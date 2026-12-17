class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        ans = []
        def rec(start,path):
            nonlocal ans

            ans.append(path[:])

            for i in range(start,len(nums)):
                if i>start and nums[i]==nums[i-1]:
                    continue

                path.append(nums[i])

                rec(i+1,path)

                path.pop()

        nums.sort()
        rec(0,[])
        return ans
