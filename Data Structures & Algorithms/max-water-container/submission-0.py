class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        l = 0
        r = len(heights) - 1
        max_vol = 0
        while l != r:
            width = r - l
            min_height = min(heights[l], heights[r])
            
            vol = width * min_height
            if vol > max_vol:
                max_vol = vol

            if min_height == heights[l]:
                l += 1
            else:
                r -= 1
        return max_vol