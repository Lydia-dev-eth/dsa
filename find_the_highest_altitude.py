class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
       max_point=0
       sum=0
       for i in range(len(gain)):
          sum+=gain[i]
          max_point=max(sum,max_point)
       return max_point
