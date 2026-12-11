# Problem: nums = [3, 1, 1, 1, 1, 2], limit = 4 → 
# Sabse lambi subarray ki length nikalo jiska sum <= limit ho (Answer: 4).

class Solution(object):
    def longSubarray(self, nums, k):
        maxl = 0
        curr_s = 0
        left = 0

        for right in range(len(nums)):
            curr_s +=nums[right]

            while curr_s > k:
                curr_s -= nums[left]
                left +=1
            if curr_s == k:
                maxl = max(maxl, right-left+1)
        return maxl

nums = [3, 1, 1, 1, 1, 2]
limit = 4
ans = Solution().longSubarray(nums, limit)
print(ans)