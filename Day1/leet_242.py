# # Given two strings s and t, return true if t is an anagram of s, and false
# otherwise.

 

# Example 1:

# Input: s = "anagram", t = "nagaram"

# Output: true

# Example 2:

# Input: s = "rat", t = "car"

# Output: false

class Solution(object):
    def isAnagram(self, s, t):
        d = {}
        if len(s) != len(t):
            return False
        for c1, c2 in zip(s, t):
            d[c1] = d.get(c1, 0)+1
            d[c2] = d.get(c2, 0)-1
        for v in d.values():
            if v !=0:
                return False
        return True
