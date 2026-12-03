class Solution:
    def maxArea(self, heights: List[int]) -> int:

        l = 0
        r = len(heights) -1
        maxAmt = 0

        while l < r:

            water = (r - l) * min(heights[l], heights[r])

            if maxAmt < water:
                maxAmt = water
            
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        return maxAmt


        