lass Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        count_zeros=0
        window_size=0
        left=0
        max_window=0
        for i in range(len(nums)):
            if nums[i]==0:
                count_zeros += 1
            while count_zeros > 1:
                if nums[left]==0:
                    count_zeros-=1
                left+=1
                window_size-=1
            
            window_size+=1
            max_window=max(window_size,max_window)
        return max_window-1
            
