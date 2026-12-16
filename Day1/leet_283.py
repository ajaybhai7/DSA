# 283. Move Zeroes
# Solved
# Easy
# Topics
# premium lock icon
# Companies
# Hint
# Given an integer array nums, move all 0's to the end of it while maintaining
# the relative order of the non-zero elements.

# Note that you must do this in-place without making a copy of the array.

 

# Example 1:

# Input: nums = [0,1,0,3,12]
# Output: [1,3,12,0,0]
# Example 2:

# Input: nums = [0]
# Output: [0]

# The brute force approch
class Solution(object):
    def MoveZeros(self, nums):
        d = []
        for x in nums:
            if x != 0:
                d.append(x)
        for y in nums:
            if y == 0:
                d.append(y)
        return d
nums = [0,1,0,3,12]
ans = Solution().MoveZeros(nums)
print(ans)

class Solution(object):
    def movezero(self, nums):
        left = 0
        for right in range(len(nums)):
            if nums[right] != 0:
                nums[left], nums[right] = nums[right], nums[left]
                left +=1
        return nums



nums = [0,1,0,3,12]
ans = Solution().movezero(nums)
print(ans)