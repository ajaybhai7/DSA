# Contains Duplicates
class Solution(object):
    def containDuplicates(self, nums):
        s = set()
        for x in nums:
            if x in s:
                return True
            s.add(x)
        return False
nums = [1, 2, 3]
ans = Solution().containDuplicates(nums)
print(ans)