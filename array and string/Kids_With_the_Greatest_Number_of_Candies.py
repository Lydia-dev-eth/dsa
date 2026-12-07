class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max_candy= max(candies)
        for i in range(len(candies)):
            if candies[i]+extraCandies>= max_candy:
                candies[i]=True
            else:
                candies[i]=False
        return candies
#Time Complexity: O(n)
#Space Complexity: O(n)
