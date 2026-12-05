class Solution:
    def findBall(self, grid: list[list[int]]) -> list[int]:
        res = list(range(len(grid[0])))

        for row in range(len(grid)):
            for ball in range(len(grid[0])):
                col = res[ball]
                if col == -1: continue
                col_nxt = col+grid[row][col]
                if col_nxt < 0 or col_nxt >= len(grid[0]) or grid[row][col_nxt] == -grid[row][col]:
                    res[ball] = -1
                    continue
                res[ball] += grid[row][col]
        
        return res
            