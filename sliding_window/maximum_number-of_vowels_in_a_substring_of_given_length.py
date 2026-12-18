class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        window_sum=0
        vowels={'a', 'e', 'i', 'o','u'}
        for i in range(k):
            if s[i] in vowels:
                window_sum+=1
        max_count= window_sum
        for i in range(k,len(s)):
            if s[i] in vowels:
                window_sum+=1
            if s[i-k] in vowels:
                window_sum-=1
            max_count=max(window_sum,max_count)
        return max_count
#time:O(n)
#space:O(1)
