class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        left = 0
        while left < len(nums)-1:
            if nums[left] == nums[left+1]:
                nums.pop(left)
                left +=1
        return len(nums), f"nums = {nums}"
nums = [2, 2, 1]
ans = Solution().removeDuplicates(nums)
print(ans)