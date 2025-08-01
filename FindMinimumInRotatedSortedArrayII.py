class Solution(object):
    def findMin(self, nums):
        # Point to the beginning and end of our list
        start = 0
        end = len(nums) - 1
        
        # Keep looking until start and end meet
        while start < end:
            # Find the number in the middle
            middle = start + (end - start) // 2
            
            # If middle number is bigger than the last number,
            # the smallest number must be on the right side
            if nums[middle] > nums[end]:
                start = middle + 1
            
            # If middle number is smaller than the last number,
            # the smallest number could be the middle or on the left side
            elif nums[middle] < nums[end]:
                end = middle
            
            # If middle number equals the last number,
            # we can't tell which side to go, so just move end one step left
            else:
                end = end - 1
        
        # When start and end meet, we found the smallest number
        return nums[start]