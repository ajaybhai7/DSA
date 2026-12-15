import heapq
class Solution(object):
    def Largetsktheliment(self, nums, k):
        h = []
        for x in nums:
            heapq.heappush(h, -x)
            if len(h) > k:
                heapq.heappop(h)
        return h[0]
nums = [3,2,1,5,6,4]
k = 2
ans = Solution().Largetsktheliment(nums, k)
print(ans)