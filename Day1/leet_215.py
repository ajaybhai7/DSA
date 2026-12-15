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

# 215. Kth Largest Element in an Array
# Solved
# Medium
# Topics
# premium lock icon
# Companies
# Given an integer array nums and an integer k, return the kth largest element 
# in the array.

# Note that it is the kth largest element in the sorted order, not the kth distinct 
# element.

# Can you solve it without sorting?

 

# Example 1:

# Input: nums = [3,2,1,5,6,4], k = 2
# Output: 5
# Example 2:

# Input: nums = [3,2,3,1,2,4,5,5,6], k = 4
# Output: 4
class Solution(object):
    def Kthlargestnum(self, nums, k):
        h = []
        for number in nums:
            heapq.heappush(h, number)
            if len(h) > k:
                heapq.heappop(h)
        return h[0]
    
