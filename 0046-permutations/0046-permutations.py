class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result = []

        def rec(start,arr):
            if start==len(arr):
                result.append(arr.copy())
                return 

            for i in range(start,len(arr)):
                arr[start],arr[i] = arr[i],arr[start]

                rec(start+1,arr)

                arr[start],arr[i] = arr[i],arr[start]

        rec(0,nums)
        return result


    
