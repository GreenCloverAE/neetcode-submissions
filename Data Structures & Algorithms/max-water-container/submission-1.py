class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # establish pointers l: start , r: end 
        l, r = 0, len(heights) - 1
        # varaible res: holds the fina area 
        res = 0
        # while l and right pointer dont meet
        while l < r:
            # calculate area = min() * r - l
            area = min(heights[l], heights[r]) * (r - l)
            res = max(res, area)
            # if l values is less than or equal to right 
            if heights[l] <= heights[r]:
                # move left pointer to the right 
                l += 1
            else:
                # move right pointer to the left otherwise
                r -= 1
        # return the result 
        return res
        