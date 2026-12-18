class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        i = 0
        while i < len(nums):
            if nums[i] == val:
                nums.pop(i)   # pop kiya toh i mat badhao!
            else:
                i += 1        # alag mila tabhi aage badho
        return len(nums)
nums = [3,2,2,3]
val = 3
ans = Solution().removeElement(nums, val)
print(ans)

s = "fly me   to   the moon  "
print(s[-1])