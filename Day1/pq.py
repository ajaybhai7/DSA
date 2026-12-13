class Solution(object):
    def Twosum(self, nums, target):
        seen = {}
        for i, n in enumerate(nums):
            need = target-n
            if need in seen:
                return seen[need], i
            seen[n] = i

class Solution(object):
    def isAnagram(self, s, t):
        mdict = {}
        if len(s) != len(t):
            return False
        for c1, c2 in zip(s, t):
            mdict[c1] = mdict.get(c1, 0)+1
            mdict[c2] = mdict.get(c2, 0)-1
        return all(v == 0 for v in mdict.values()), mdict
s = "anagram"
t = "nagaram"
ans = Solution().isAnagram(s, t)
print(ans)