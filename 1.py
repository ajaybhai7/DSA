class Solution(object):
    def addTwoNumbers(self, l1, l2):
        if len(l1) != len(l2):
            return None
        i = 0
        l3 = []
        while i<(len(l1)):
            sam = l1[i]+l2[i]
            if sam > 9:
                sam = 0
                l3.append(sam)
                i +=1
            
            l3.append(sam+1)
            i +=1
        return l3
l1 = [2,4,3]
l2 = [5,6,4]
ans = Solution().addTwoNumbers(l1, l2)
print(ans)