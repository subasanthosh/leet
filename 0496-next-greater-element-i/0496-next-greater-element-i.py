class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        
        l = []
        flag = 0
        for i in nums1:
            for j in range(len(nums2)):
                if nums2[j]==i:
                    flag+=1
                    for k in nums2[j:]:
                        if k>i:
                            l.append(k)
                            break
                    break
            if flag!=len(l):
                l.append(-1)
        return l