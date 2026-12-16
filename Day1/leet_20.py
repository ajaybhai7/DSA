class Solution(object):
    def validparentheses(self, nums):
        stac = []
        for x in nums:
            if x in nums:
                nums.pop(x)
            stac.append(x)
        if not stac:
            return True
        return False