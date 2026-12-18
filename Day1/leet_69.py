class Solution(object):
    def mySqrt(self, x):
        """
        :type x: int
        :rtype: int
        """
        i = 2
        xx = 0
        while i < 11:
            xx = x % i
            if xx != 0:
                return xx
            else:
                i +=1
x = 4
ans = Solution().mySqrt(x)
print(ans)