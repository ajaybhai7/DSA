class Solution(object):
    def Twosum(self, nums, target):
        seen = {}
        for i, n in enumerate(nums):
            need = target-n
            if need in seen:
                return seen[need], i
            seen[n] = i
