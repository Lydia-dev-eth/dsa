class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        i=0
        count=0
        m=len(flowerbed)
        while i<m:
            if flowerbed[i]==0:
                left=(i==0 or flowerbed[i-1]==0)
                right=(i==m-1 or flowerbed[i+1]==0)
                if right and left:
                    count+=1
                    i+=2
                    continue
            
            i+=1
        return count>=n
# time: O(n)
# space: O(n)
