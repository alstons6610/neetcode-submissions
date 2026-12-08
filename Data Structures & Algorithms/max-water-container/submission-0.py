class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max = 0
        left, right = 0, len(heights) - 1

        #formula to calculate water is (right - left) * 
       # min(heights[right, heights[left]]) 

        while left < right:
            if (right - left) * min(heights[left], heights[right]) > max:
                max = (right - left) * min(heights[left], heights[right])
            if min(heights[left], heights[right]) == heights[left]:
                left += 1
            elif min(heights[left], heights[right]) == heights[right]:
                right -= 1
        
        return max


