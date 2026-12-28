from collections import Counter
class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        count=Counter(arr)
        set1=set()
        for i in count.values():
            if i in set1:
                return False
            set1.add(i)
        return True
#time: O{n)
#space:O(n)
        
