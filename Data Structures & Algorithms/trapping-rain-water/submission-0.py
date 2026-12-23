class Solution:
    def trap(self, heights: List[int]) -> int:
        n = len(heights)
        if n == 0:
            return 0

        left_max = [0] * n
        right_max = [0] * n
        left_max[0] = heights[0]
        right_max[n-1] = heights[n-1]

        for i in range(1, n):
            left_max[i] = max(left_max[i-1], heights[i])
        
        for i in range(n-2, -1, -1):
            right_max[i] = max(right_max[i+1], heights[i])

        total_trapped_water = 0
        for i in range(n):
            total_trapped_water += max(0, min(left_max[i], right_max[i]) - heights[i])

        return total_trapped_water