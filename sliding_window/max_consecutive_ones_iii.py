class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        count_zero=0
        window_size=0
        index=0
        maxi=0
        for i in range(len(nums)):
            window_size+=1
            if nums[i]==0:
                count_zero+=1
            while count_zero>k:
                if nums[index]==0:
                    count_zero-=1
                index+=1
                window_size-=1
            maxi=max(window_size,maxi)
        return maxi
            
            
            

            



