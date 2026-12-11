# 209. Minimum Size Subarray Sum
# Medium Topics premium lock icon Companies
# Given an array of positive integers nums and a positive integer target, 
# return the minimal length of a subarray whose sum is greater than or equal to target. 
# If there is no such subarray, return 0 instead.

 

# Example 1:

# Input: target = 7, nums = [2,3,1,2,4,3]
# Output: 2
# Explanation: The subarray [4,3] has the minimal length under the problem constraint.
# Example 2:

# Input: target = 4, nums = [1,4,4]
# Output: 1
# Example 3:

# Input: target = 11, nums = [1,1,1,1,1,1,1,1]
# Output: 0
class Solution(object):
    def minSubArrayLen(self, nums, t):
        minl = float("inf")
        curr_sum = 0
        left = 0
        for right in range(len(nums)):
            curr_sum += nums[right]

            while curr_sum >= t:
                minl = min(minl, right-left+1)
                curr_sum -= nums[left]
                left +=1
        if minl == float("inf"):
            return 0
        return minl





target = 7
nums = [2,3,1,2,4,3]