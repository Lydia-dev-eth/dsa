class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        first=float("inf")
        second=float("inf")
        for i in range(len(nums)):
            if nums[i]<= first:
                first=nums[i]
            elif second >= nums[i]:
                second= nums[i]
            else:
                return True
        return False
  # time:O(n)
  # space:O(n)


 
