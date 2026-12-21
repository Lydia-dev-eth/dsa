class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        nums1=set(nums1)
        nums2=set(nums2)
        dif=[[],[]]
        for i in nums1:
            if i not in nums2:
                dif[0].append(i)
        for i in nums2:
            if i not in nums1:
                dif[1].append(i)
        return dif
