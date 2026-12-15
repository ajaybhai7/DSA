import heapq

# h = []
# heapq.heappush(h,10)
# heapq.heappush(h, 4)
# heapq.heappush(h, 11)
# heapq.heappush(h, 3)
# print("gate: ", h[0])
# print("bahar nikla: ", heapq.heappop(h))
# print("Naya Gate: ", h[0])

# nums = [3, 2, 1, 5, 6, 4]
# k = 2
# h = []
# for n in nums:
#     heapq.heappush(h, n)
#     if len(h) > k:
#         heapq.heappop(h)
# print(h[0])

class Solution(object):
    def Kthlargestnum(self, nums, k):
        h = []
        for number in nums:
            heapq.heappush(h, number)
            if len(h) > k:
                heapq.heappop(h)
        return h[0]
    
