class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        n = 1<<len(nums)
        res = []
        for i in range(n):
            s = "0"*(len(nums)-len(bin(i)[2:]))
            s += bin(i)[2:]
            print(s)
            temp = []
            for j in range(len(s)):
                if int(s[j]):
                    temp.append(nums[j])
            res.append(temp)

        return (res)
