class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product_list=[1]*len(nums)
        prefix=1
        for i in range(len(nums)):
             product_list[i] = prefix
             prefix *= nums[i]
            
        sufix=1
        for i in range(len(nums)-1,-1,-1):
            product_list[i]*=sufix
            sufix*=nums[i] 
        return product_list
  # time: O(n)
  # space:O(n)
