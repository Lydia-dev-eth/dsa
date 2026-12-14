class Solution:
    def maxArea(self, height: list[int]) -> int:
        left=0
        right=len(height)-1
        area=0
        max_area=0
        while left<right:
            area= min(height[left] ,height[right])* (right-left)
            if height[left]< height[right]:
                left+=1
            else:
                right-=1
            max_area=max(max_area,area)
        return max_area
            
       
#time=O(n)
#space=O(1)
