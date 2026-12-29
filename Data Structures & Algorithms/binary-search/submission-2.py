class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #Binary search method, time: O(logn)
        #Method: find middle of the array mid < target move right. mid > target, move left. get new middle and keep searching. 
        l, r = 0, len(nums) - 1
        # set l pointer start, right at end
       
        #condtion is set so the left pointer isnt greater than right 
        while l <= r:
            # use middle to perform binary search calculation 
            mid = (l + r) // 2
            # if the middle value is the same as target return it 
            if nums[mid] == target:
                return mid
                # if its less than target we can move to the right of it, new middle 
            elif nums[mid] < target:
                l = mid + 1
                # otherwise middle is greater than target move left of it, new middle 
            else:
                r = mid - 1
        # target isnt in the list, return -1 
        return -1
        