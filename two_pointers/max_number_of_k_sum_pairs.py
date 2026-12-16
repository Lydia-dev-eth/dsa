from collections import Counter
class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
         hash_map=Counter(nums)
         count=0
         for i in hash_map:
             if i< k-i:
                count+=min(hash_map[i],hash_map[ k-i])
         if k%2==0:
            count+=hash_map[k//2]//2
         return count

# Time Complexity: O(n)
# Space Complexity: O(n)
