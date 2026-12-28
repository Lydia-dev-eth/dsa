class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        col = Counter()
        count=0
        for i in range(len(grid)):
            list1=[]
            for j in range(len(grid)):
                list1.append(grid[j][i])
            col[tuple(list1)] += 1
        for i in range(len(grid)):
                count+=col[tuple(grid[i])]
        return count
# time: O(n)
# space: O(n)
