# You are given an array of integers nums, there is a sliding window of size k 
# which is moving from the very left of the array to the very right. 
# You can only see the k numbers in the window. Each time the sliding window 
# moves right by one position.

# Return the max sliding window.

 

# Example 1:

# Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
# Output: [3,3,5,5,6,7]
# Explanation: 
# Window position                Max
# ---------------               -----
# [1  3  -1] -3  5  3  6  7       3
#  1 [3  -1  -3] 5  3  6  7       3
#  1  3 [-1  -3  5] 3  6  7       5
#  1  3  -1 [-3  5  3] 6  7       5
#  1  3  -1  -3 [5  3  6] 7       6
#  1  3  -1  -3  5 [3  6  7]      7

class Solution(object):
    def maxSlidingWindow(self, nums, k):
        max_num = 0
        curr_num = 0
        max_l = []
        left = 0
        for right in range(len(nums)):
            curr_num = nums[right]
            max_num = max(max_num, curr_num)
            if right-left + 1 == k:
                max_l.append(max_num)
                left +=1
                
        return max_l
nums = [1,3,-1,-3,5,3,6,7]
k = 3
ans = Solution().maxSlidingWindow(nums, k)
print(ans)