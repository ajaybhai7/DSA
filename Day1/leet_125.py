
class Solution(object):
    def ValidPalindrome(self, n):
        d = []
        for c in n:
            if c.isalnum():
                key = "".join(c)
                d.append(key.lower())
            continue
        if d == d[::-1]:
            return True
        return False 
class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        left = 0
        right = len(s)-1
        while left < right:
            if not s[left].isalnum():
                left +=1
                continue
            elif not s[right].isalnum():
                right -=1
                continue
            elif s[left].lower() != s[right].lower():
                return False
            left +=1
            right -=1
        return True
s = "A man, a plan, a canal: Panama"
# ans = Solution().ValidPalindrome(s)
ans1 = Solution().isPalindrome(s)
# print(ans)
print(ans1)
