lass Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        slow=0
        count=0
        for fast in range(len(nums)):
            if nums[fast]!=0:
                nums[slow]=nums[fast]
                slow+=1
            else:
                count+=1
        start=len(nums)-count
        for i in range(start,len(nums)):
            nums[i]=0
        return nums
time: O(n)
space:O(1)
